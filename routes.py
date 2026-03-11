from flask import Blueprint, request, jsonify, current_app
import hmac
import hashlib
from werkzeug.security import check_password_hash
from.models import Wallet, LedgerTransaction
from auth.models import User
from utils.database import db

wallet_bp = Blueprint('wallet', __name__)

def verify_qr_token(token, user_id):
 
    secret_key = current_app.config.encode('utf-8')
    msg = str(user_id).encode('utf-8')
    expected_hmac = hmac.new(secret_key, msg, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected_hmac, token)

@wallet_bp.route('/charge', methods=)
def charge_wallet():
    data = request.get_json()
    user_id = data.get('user_id')
    qr_token = data.get('qr_token')
    merchant_id = data.get('merchant_id')
    amount = float(data.get('amount', 0))
    pin = data.get('pin')

    #verify the QR and its authenticity
    if not verify_qr_token(qr_token, user_id):
        return jsonify({"error": "Invalid or tampered QR code"}), 401

    #verify the password or pin using Charm's model
    user = User.query.get(user_id)
    if not user or not check_password_hash(user.password, pin): 
        return jsonify({"error": "Invalid PIN"}), 401

    if amount <= 0:
        return jsonify({"error": "Purchase amount must be greater than zero"}), 400

    # 3. Atomic Database Transaction
    try:
        with db.session.begin(): 
            
            # Fetch the wallet and lock the row (Pessimistic locking) to prevent race conditions
            wallet = db.session.query(Wallet).filter_by(user_id=user_id).with_for_update().first()

            if not wallet:
                return jsonify({"error": "Wallet not found"}), 404

            # Check if user has enough credit
            if wallet.balance < amount:
                return jsonify({"error": "Insufficient funds"}), 400

            # Deduct the cost from the wallet
            wallet.balance -= amount

            # Record the transaction in the ledger
            new_tx = LedgerTransaction(
                wallet_id=wallet.id,
                trader_id=merchant_id,
                amount=-amount
            )
            db.session.add(new_tx)

        # hip hip hoo!! ray!!
        return jsonify({
            "message": "Payment successful",
            "new_balance": float(wallet.balance)
        }), 200

    except Exception as e:
        current_app.logger.error(f"Transaction failed: {e}")
        return jsonify({"error": "Transaction failed. Please try again."}), 500
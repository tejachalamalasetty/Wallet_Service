from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.ledger import LedgerEntry
from app.models.wallet import Wallet


class WalletService:

    @staticmethod
    def create_wallet(db: Session, user_id: str) -> Wallet:
        existing_wallet = (
            db.query(Wallet)
            .filter(Wallet.user_id == user_id)
            .first()
        )

        if existing_wallet:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Wallet already exists."
            )

        wallet = Wallet(
            user_id=user_id,
            balance=Decimal("0.00"),
        )

        db.add(wallet)
        db.commit()
        db.refresh(wallet)

        return wallet

    @staticmethod
    def get_wallet(db: Session, user_id: str) -> Wallet:
        wallet = (
            db.query(Wallet)
            .filter(Wallet.user_id == user_id)
            .first()
        )

        if wallet is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Wallet not found."
            )

        return wallet

    @staticmethod
    def credit_wallet(
        db: Session,
        user_id: str,
        amount: Decimal,
    ) -> Wallet:

        try:
            wallet = (
                db.query(Wallet)
                .filter(Wallet.user_id == user_id)
                .with_for_update()
                .first()
            )

            if wallet is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Wallet not found."
                )

            wallet.balance += amount

            ledger = LedgerEntry(
                wallet_id=wallet.id,
                transaction_type="CREDIT",
                amount=amount,
                balance_after=wallet.balance,
            )

            db.add(ledger)

            db.commit()

            db.refresh(wallet)

            return wallet

        except Exception:
            db.rollback()
            raise

    @staticmethod
    def debit_wallet(
        db: Session,
        user_id: str,
        amount: Decimal,
    ) -> Wallet:

        try:
            wallet = (
                db.query(Wallet)
                .filter(Wallet.user_id == user_id)
                .with_for_update()
                .first()
            )

            if wallet is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Wallet not found."
                )

            if wallet.balance < amount:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Insufficient balance."
                )

            wallet.balance -= amount

            ledger = LedgerEntry(
                wallet_id=wallet.id,
                transaction_type="DEBIT",
                amount=amount,
                balance_after=wallet.balance,
            )

            db.add(ledger)

            db.commit()

            db.refresh(wallet)

            return wallet

        except Exception:
            db.rollback()
            raise

    @staticmethod
    def get_ledger(
        db: Session,
        user_id: str,
    ):
        wallet = WalletService.get_wallet(db, user_id)

        return (
            db.query(LedgerEntry)
            .filter(LedgerEntry.wallet_id == wallet.id)
            .order_by(LedgerEntry.created_at.desc())
            .all()
        )
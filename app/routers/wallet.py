from decimal import Decimal

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.services.wallet_service import WalletService


router = APIRouter(
    prefix="/wallet",
    tags=["Wallet"],
)


@router.post("")
def create_wallet(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return WalletService.create_wallet(
        db=db,
        user_id=current_user.username,
    )


@router.get("")
def get_wallet(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return WalletService.get_wallet(
        db=db,
        user_id=current_user.username,
    )


@router.post("/credit")
def credit_wallet(
    amount: Decimal,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return WalletService.credit_wallet(
        db=db,
        user_id=current_user.username,
        amount=amount,
    )


@router.post("/debit")
def debit_wallet(
    amount: Decimal,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return WalletService.debit_wallet(
        db=db,
        user_id=current_user.username,
        amount=amount,
    )


@router.get("/ledger")
def get_ledger(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return WalletService.get_ledger(
        db=db,
        user_id=current_user.username,
    )
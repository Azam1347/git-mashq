import os
import sys
from pathlib import Path

if __package__ is None:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    __package__ = "asaxiy"

os.environ.setdefault(
    "DATABASE_URL",
    "postgresql+psycopg://javad9707@localhost:5432/asaxiy_db",
)

from sqlmodel import Session, select
from .database import make_engine
from .models import Kategoriya
from .crud import (
    kategoriya_yaratish, mahsulot_yaratish, mahsulot_olish,
    mahsulot_yangilash, mahsulot_ochirish, mahsulotlar_royxati,
)
from .schemas import KategoriyaKirish, MahsulotKirish, MahsulotYangilash

engine = make_engine()
with Session(engine) as session:
    kategoriya = session.exec(
        select(Kategoriya).where(Kategoriya.nomi == "13-dars kitoblari")
    ).first()
    if not kategoriya:
        kategoriya = kategoriya_yaratish(
            session, KategoriyaKirish(nomi="13-dars kitoblari")
        )

    mahsulot = mahsulot_yaratish(session, MahsulotKirish(
        kategoriya_id=kategoriya.id,
        nomi="13-dars Python kitobi",
        narxi=120000,
        ombor_qoldigi=5,
    ))
    print("CREATE:", mahsulot.id, mahsulot.narxi)
    print("READ:", mahsulot_olish(session, mahsulot.id).nomi)
    print("LIST:", len(mahsulotlar_royxati(session, kategoriya.id)))
    yangisi = mahsulot_yangilash(
        session, mahsulot.id, MahsulotYangilash(narxi=135000)
    )
    print("UPDATE:", yangisi.narxi)
    mahsulot_ochirish(session, mahsulot.id)
    print("DELETE:", len(mahsulotlar_royxati(session, kategoriya.id)))
engine.dispose()
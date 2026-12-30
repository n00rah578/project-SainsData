from config.constants import CATEGORY_CSS_MAP


def format_rp(angka) -> str:
    return f"Rp {angka:,.0f}".replace(",", ".")


def format_ribuan(angka) -> str:
    return f"{int(angka):,}".replace(",", ".")


def get_kat_class(kategori: str) -> str:
    return CATEGORY_CSS_MAP.get(kategori, "kat-taman")


def get_dominant_age(item: dict) -> tuple[str, str, int]:
    """Mengembalikan (key_usia, label_indonesia, persentase) terbesar."""
    groups = [
        ("young", "Remaja (Young)", item.get("young", 35)),
        ("adult", "Dewasa (Adult)", item.get("adult", 48)),
        ("old", "Lansia (Old)", item.get("old", 17)),
    ]
    return max(groups, key=lambda g: g[2])
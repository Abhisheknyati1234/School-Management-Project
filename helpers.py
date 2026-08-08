# app/utils/helpers.py
from math import ceil
from typing import Any, Dict, List

def paginate(data: List[Any], page: int = 1, page_size: int = 10) -> Dict[str, Any]:
    """Paginate list results for API responses."""
    total = len(data)
    start = (page - 1) * page_size
    end = start + page_size
    results = data[start:end]
    return {
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": ceil(total / page_size) if page_size else 1,
        "results": results,
    }

def format_name(name: str) -> str:
    """Capitalize each word in a name."""
    return " ".join(word.capitalize() for word in name.split())

def safe_get(obj: dict, key: str, default=None):
    """Safe dictionary key getter."""
    return obj[key] if key in obj else default

def to_dict(model_obj) -> dict:
    """Convert SQLAlchemy model instance to dict."""
    return {c.name: getattr(model_obj, c.name) for c in model_obj.__table__.columns}

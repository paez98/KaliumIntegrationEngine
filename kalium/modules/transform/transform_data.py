from typing import Any


def transform_data(raw_data: dict[str, Any], source: str) -> dict[str, Any]:
    transformers = {
        "client": parse_client,
        "order": parse_order,
        "inventory": parse_inventory,
    }
    try:
        transformer = transformers[source]
    except KeyError:
        sources = "".join(transformers.keys())
        raise ValueError(f"Fuente {source} desconocida. Fuentes disponibles: {sources}")

    return transformer(raw_data)


def parse_client(data: dict[str, Any]) -> dict[str, Any]:
    data_parsed = {
        "name": data.get("name", "").strip().title(),
        "email": data.get("email", "").strip().lower(),
        "phone": data.get("phone").strip() if data.get("phone") else "",
        "address": data.get("address", "").strip(),
    }
    return data_parsed


def parse_order(data: dict[str, Any]) -> dict[str, Any]:
    items = data.get("items", [])
    total = data.get("total")
    calcule_total = 0
    if total == 0 or total is None:
        for item in items:
            quantity = int(item.get("quantity", 0))
            item_price = item.get("unit_price")
            item_amount = quantity * item_price
            calcule_total += item_amount
    data_parsed = {
        "order_id": data.get("order_id", "").strip().upper(),
        "client_id": data.get("client_id", "").strip().upper(),
        "items": data.get("items", []),
        "total": calcule_total if calcule_total else total,
    }

    return data_parsed


def parse_inventory(data: dict[str, Any]) -> dict[str, Any]:
    
    return {
        "product_id": data.get("product_id", ""),
        "name": str(data.get("name", "")).strip().upper(),
        "stock": int(data.get("stock", 0)),
        "price": data.get("price", 0.0),
    }

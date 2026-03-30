_VALIDATION_SCHEMAS: dict = {
    "client": {
        "name": {"required": True, "type": str},
        "email": {"required": True, "type": str},
    },
    "order": {
        "order_id": {"required": True, "type": str},
        "client_id": {"required": True, "type": str},
        "items": {"required": True, "type": list},
    },
    "inventory": {
        "product_id": {"required": True, "type": str},
        "name": {"required": True, "type": str},
        "stock": {"required": True, "type": int},
        "price": {"required": False, "type": float},
    },
}


def validate_record(raw_data: dict, source: str) -> tuple:
  
    errors: list[str] = []
    schema = _VALIDATION_SCHEMAS.get(source)
    if schema is None:
        errors.append(f"Fuente desconocida: {source}")
        return False, errors

    for field, rules in schema.items():
        value = raw_data.get(field)
        is_required = rules.get("required", True)
        expected_type = rules.get("type")

        
        is_empty = value in (None, "", [], {}) or (
            isinstance(value, str) and not value.strip()
        )

        
        if is_empty:

            errors.append(f"Campo obligatorio ausente o vacío: '{field}'")
            continue
        
        if expected_type in (int, float):
            try:
                expected_type(
                    value
                )  
            except (ValueError, TypeError):
                errors.append(
                    f"El campo {field} debe ser convertible a {expected_type}, recibido: {value}"
                )

        elif expected_type in (list, dict, str):
            if not isinstance(value, expected_type):
                errors.append(
                    f"El campo {field} debe ser de tipo {expected_type.__name__}, recibido: {value}"
                )

    is_valid = len(errors) == 0
    return is_valid, errors

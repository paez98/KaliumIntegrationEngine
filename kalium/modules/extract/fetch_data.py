def fetchExternalData():
    """Funcion para simular la llamda a una API"""
    return [
        {
            "id": "CLT-001",
            "source": "client",
            "data": {
                "name": "adrián páez",
                "email": "ADRIAN.PAEZ@kalium.com",
                "phone": "+18091234567",
                "address": "Santo Domingo, RD",
            },
        },
        {
            "id": "CLT-002",
            "source": "client",
            "data": {
                "name": "maría gonzález",
                "email": "MARIA.GONZALEZ@empresa.es",
                "phone": "+34911222333",
                "address": "Madrid, España",
            },
        },
        {
            "id": "ORD-001",
            "source": "orders",
            "data": {
                "order_id": "PED-20260325",
                "client_id": "CLT-001",
                "items": [
                    {"product_id": "INV-001", "quantity": 2, "unit_price": 49.99},
                    {"product_id": "INV-002", "quantity": 1, "unit_price": 129.50},
                ],
                "total": None,
            },
        },
        {
            "id": "CLT-003",
            "source": "client",
            "data": {
                "name": None,
                "email": "invalido-email",
                "phone": "5551234",
                "address": "Ciudad de México",
            },
        },
        {
            "id": "CLT-004",
            "source": "client",
            "data": {
                "name": "Carlos López",
                "email": "carlos@mail.com",
                "phone": None,
                "address": "Buenos Aires, Argentina",
            },
        },
        {
            "id": "INV-004",
            "source": "inventory",
            "data": {
                "product_id": "INV-004",
                "name": None,
                "stock": "cuarenta",
                "price": "abc",
            },
        },
    ]

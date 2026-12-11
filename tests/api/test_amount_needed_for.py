def test_amount_needed_for_missing_game(client):
    r = client.get("api/games/9999999/items/775/amountNeededFor?ingredient=130")

    assert r.status_code == 404
    assert r.json == {"error": "Game not found or failed to load data"}

def test_amount_needed_for_success(client):
    """GET amountNeededFor returns correct result. (product: Crafting Table, ingredient: Planks)"""

    r = client.get("/api/games/1/items/775/amountNeededFor?ingredient=130")

    assert r.status_code == 200
    assert r.mimetype == "application/json"
    assert isinstance(r.json, dict)

    assert "ingredient" in r.json
    assert "amount_needed" in r.json

    assert r.json["ingredient"] == "Planks"
    assert r.json["amount_needed"] == 4.0

def test_amount_needed_for_success_rec_true(client):
    """GET amountNeededFor returns correct result for recursive=True. (product: Iron Pickaxe, ingredient: Logs)"""
    r = client.get("/api/games/1/items/786/amountNeededFor?ingredient=812&recursive=true")

    assert r.status_code == 200
    assert r.mimetype == "application/json"
    assert isinstance(r.json, dict)

    assert "ingredient" in r.json
    assert "amount_needed" in r.json

    assert r.json["ingredient"] == "Logs"
    assert r.json["amount_needed"] == 0.25

def test_amount_needed_for_success_rec_false(client):
    """GET amountNeededFor returns correct result for recursive=False. (product: Iron Pickaxe, ingredient: Logs)"""
    r = client.get("/api/games/1/items/786/amountNeededFor?ingredient=812&recursive=false")

    assert r.status_code == 200
    assert r.mimetype == "application/json"
    assert isinstance(r.json, dict)

    assert "ingredient" in r.json
    assert "amount_needed" in r.json

    assert r.json["ingredient"] == "Logs"
    assert r.json["amount_needed"] == None

def test_amount_needed_for_success_no_connection(client):
    """GET amountNeededFor returns None when two items have no connection. (product: Enchanting Table, ingredient: Cookie)"""
    r = client.get("/api/games/1/items/798/amountNeededFor?ingredient=582&recursive=true")

    assert r.status_code == 200
    assert r.mimetype == "application/json"
    assert isinstance(r.json, dict)

    assert "ingredient" in r.json
    assert "amount_needed" in r.json

    assert r.json["ingredient"] == "Cookie"
    assert r.json["amount_needed"] == None


def test_amount_needed_for_missing_ingredient(client):
    """Should return 400 when no ingredient is provided"""

    r = client.get("/api/games/1/items/203/amountNeededFor")

    assert r.status_code == 400
    assert r.mimetype == "application/json"
    assert isinstance(r.json, dict)

    assert "error" in r.json
    assert "No ingredient provided" in r.json["error"]

def test_amount_needed_for_invalid_product(client):
    """Should return 404 when item does not exist"""

    r = client.get(
        "/api/games/1/items/999999/amountNeededFor"
        "?ingredient=1"
    )

    assert r.status_code == 404
    assert r.mimetype == "application/json"
    assert isinstance(r.json, dict)

    assert "error" in r.json
    assert r.json["error"] == "Item not found"

def test_amount_needed_for_invalid_ingredient(client):
    """Should return 404 when item does not exist"""

    r = client.get(
        "/api/games/1/items/1/amountNeededFor"
        "?ingredient=9999999"
    )

    assert r.status_code == 404
    assert r.mimetype == "application/json"
    assert isinstance(r.json, dict)

    assert "error" in r.json
    assert r.json["error"] == "Item not found"
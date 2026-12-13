"""Мінімальна реалізація правила призначення майстра в RepairDesk."""

from copy import deepcopy


def assign_technician(request: dict, technician: dict) -> dict:
    """Призначає майстра або повертає відмову без зміни заявки."""
    updated_request = deepcopy(request)

    if request.get("status") != "new":
        return {"success": False, "reason": "Заявка не має статусу new",
                "request": updated_request}

    if request.get("technician_id") not in (None, ""):
        return {"success": False, "reason": "До заявки вже призначено майстра",
                "request": updated_request}

    if not technician.get("active", False):
        return {"success": False, "reason": "Майстер неактивний",
                "request": updated_request}

    required_level = request.get("required_level")
    technician_level = technician.get("level")
    if not isinstance(required_level, int) or not isinstance(technician_level, int):
        return {"success": False, "reason": "Некоректно задано рівень допуску",
                "request": updated_request}

    if technician_level < required_level:
        return {"success": False, "reason": "Недостатній рівень допуску",
                "request": updated_request}

    updated_request["technician_id"] = technician["id"]
    updated_request["status"] = "in_progress"
    return {"success": True, "reason": "Майстра успішно призначено",
            "request": updated_request}


if __name__ == "__main__":
    sample_request = {
        "id": 101, "status": "new", "technician_id": None, "required_level": 2
    }
    sample_technician = {"id": 7, "active": True, "level": 2}
    result = assign_technician(sample_request, sample_technician)
    print("Результат:", result["reason"])
    print("Заявка після перевірки:", result["request"])

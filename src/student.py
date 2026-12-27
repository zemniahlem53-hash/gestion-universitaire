def create_student(name, email, phone=None):
    """Crée un étudiant après validation et normalisation des champs."""
    if not name or not name.strip():
        raise ValueError("Le nom est obligatoire.")

    if not email or not email.strip():
        raise ValueError("L'adresse e-mail est obligatoire.")

    normalized_email = email.strip().lower()

    if "@" not in normalized_email:
        raise ValueError("L'adresse e-mail est invalide.")

    normalized_phone = phone.strip() if phone and phone.strip() else None

    if normalized_phone and not normalized_phone.lstrip("+").isdigit():
        raise ValueError("Le numéro de téléphone est invalide.")

    return {
        "name": name.strip(),
        "email": normalized_email,
        "phone": normalized_phone
    }


def search_student(students, keyword):
    """Retourne les étudiants dont le nom contient le mot-clé (insensible à la casse)."""
    normalized_keyword = keyword.strip().casefold()
    return [
        student for student in students
        if normalized_keyword in student["name"].casefold()
    ]
from app import app


def main():
    """Exercise the main pages without starting a browser."""
    client = app.test_client()

    checks = [
        ("GET search page", client.get("/"), 200),
        ("POST search page", client.post("/search", data={"Institution": "Univer"}), 200),
        ("GET browse page", client.get("/browse"), 200),
        ("GET add page", client.get("/add"), 200),
    ]

    for name, response, expected_status in checks:
        if response.status_code != expected_status:
            raise SystemExit(f"{name} failed: expected {expected_status}, got {response.status_code}")

    add_response = client.post(
        "/add",
        data={
            "Institution": "Smoke Test University",
            "InvoiceDate": "2026-04-27",
            "Instructor": "Test Instructor",
            "InvoiceNumber": "SMOKE-1",
            "Email": "test@example.com",
            "AdminKey": "smoke",
            "Usercode": "test",
            "AdminCount": "1",
            "show_extra_questions": "Yes",
            "Q91": "Question one?",
            "Q92": "Question two?",
        },
        follow_redirects=False,
    )
    if add_response.status_code != 302:
        raise SystemExit(f"POST add failed: expected 302, got {add_response.status_code}")

    edit_url = add_response.headers["Location"]
    edit_response = client.post(
        edit_url,
        data={
            "Institution": "Smoke Test College",
            "InvoiceDate": "2026-04-27",
            "Instructor": "Updated Instructor",
            "InvoiceNumber": "SMOKE-2",
            "Email": "updated@example.com",
            "AdminKey": "smoke",
            "Usercode": "test",
            "AdminCount": "2",
            "show_extra_questions": "No",
        },
        follow_redirects=False,
    )
    if edit_response.status_code != 302:
        raise SystemExit(f"POST edit failed: expected 302, got {edit_response.status_code}")

    customer_id = edit_url.rstrip("/").split("/")[-1]
    delete_response = client.post(f"/delete/{customer_id}", follow_redirects=False)
    if delete_response.status_code != 302:
        raise SystemExit(f"POST delete failed: expected 302, got {delete_response.status_code}")

    print("Smoke tests passed.")


if __name__ == "__main__":
    main()

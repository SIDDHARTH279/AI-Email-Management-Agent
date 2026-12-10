from app.gmail.cleaner import clean_email_body


def main():

    sample_email = """
    Hello Siddharth,

    Welcome to our platform!

    Visit our website:
    https://example.com/welcome?tracking=12345

    Contact us at support@example.com

    Please follow us for more updates.

    Regards,
    Support Team
    """

    cleaned_email = clean_email_body(sample_email)

    print("\n========== ORIGINAL EMAIL ==========\n")
    print(sample_email)

    print("\n========== CLEANED EMAIL ==========\n")
    print(cleaned_email)


if __name__ == "__main__":
    main()
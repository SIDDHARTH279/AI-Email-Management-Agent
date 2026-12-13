from app.gmail.service import get_gmail_message_labels


def main():

    email_id = "1a26c0350941554a"
    expected_label_id = "Label_3"

    labels = get_gmail_message_labels(email_id)

    print("Applied label IDs:", labels)

    assert expected_label_id in labels

    print("\nGmail label verification passed!")


if __name__ == "__main__":
    main()
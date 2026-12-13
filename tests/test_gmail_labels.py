from app.gmail.service import create_gmail_label


def main():

    labels = [
        "AI-Agent/Work",
        "AI-Agent/Personal",
        "AI-Agent/Finance",
        "AI-Agent/Promotions",
        "AI-Agent/Notifications"
    ]

    for name in labels:
        result = create_gmail_label(name)

        print(
            f"{result['name']}: {result['status']}"
        )

    print("\nGmail label creation test completed!")


if __name__ == "__main__":
    main()
class Student:
    def __init__(self, name, email, skills):
        self.name = name
        self.email = email
        self.skills = skills
        self.applications = []

    def add_application(self, company, role, status="Applied"):
        application = {
            "company": company,
            "role": role,
            "status": status
        }
        self.applications.append(application)

    def update_status(self, company, new_status):
        for application in self.applications:
            if application["company"].lower() == company.lower():
                application["status"] = new_status
                return True
        return False

    def show_profile(self):
        print("\n--- Student Profile ---")
        print("Name:", self.name)
        print("Email:", self.email)
        print("Skills:", ", ".join(self.skills))

    def show_applications(self):
        print("\n--- Applications ---")

        if not self.applications:
            print("No applications found.")
            return

        for index, application in enumerate(self.applications, start=1):
            print(
                f"{index}. {application['company']} | "
                f"{application['role']} | "
                f"{application['status']}"
            )


def search_application(student, company):
    results = []

    for application in student.applications:
        if company.lower() in application["company"].lower():
            results.append(application)

    return results


def main():
    student = Student(
        "Dhiraj Nikam",
        "dhiraj@example.com",
        ["Python", "Java", "SQL", "Power BI"]
    )

    student.add_application("TCS", "Python Developer")
    student.add_application("Infosys", "Java Developer")
    student.add_application("Accenture", "Data Analyst")

    student.update_status("TCS", "Interview")

    student.show_profile()
    student.show_applications()

    print("\n--- Search Result ---")

    results = search_application(student, "TCS")

    for application in results:
        print(
            f"Company: {application['company']}, "
            f"Role: {application['role']}, "
            f"Status: {application['status']}"
        )


if __name__ == "__main__":
    main()

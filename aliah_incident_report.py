while True:
    
    print("=== STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")
    print("1. Submit a new report")
    print("2. Review all submitted reports")
    print("3. Update report status")
    print("4. Count reports by status")
    print("5. Exit")
    select = input("choose: ")
    if select == "1":
        print("=== SUBMIT NEW REPORT ===")
        name = input("Enter reporter name: ")
        submit = input("Enter incident type (lost id / room issue / lab equipment damage / bullying): ")
        priority = input("Enter priority (low / medium / high): ")
        description = input("Enter incident description: ")
        evidence = input("Is there evidence attached? (yes / no): ")

    elif select == "2":
        print("=== ALL SUBMITTED REPORTS ===")
        print("Reporter Name: " + name)
        print("Incident Type: " + submit)
        print("Priority: " + priority)
        print("Description: " + description)
        print("Evidence Attached: " + evidence)
        print("Current Status: ")
    elif select == "3":
        print("=== UPDATE REPORT STATUS ===")
        update = input("Enter Report ID to update: ")
    elif select == "4":
        print("=== REPORT STATUS COUNTS ===")
    elif select == "5":
        print("exiting program")
        break

         
    

    # submit = input("1. Submit a new report")
    # review = input("2. Review all submitted reports")
    # update = input("3. Update report status")
    # count = input("4. Count reports by status")
    # exit = print("5. Exit")

# print("=== STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")

# print("1. Submit a new report")
# print("2. Review all submitted reports")
# print("3. Update report status")
# print("4. Count reports by status")
# print("5. Exit")

# select = input("Select")
#     if select == "5":
#         break
# # def review_report(status, on_progress, for_review):
# #     if status == "completed":
# #         return "Completed"
# #     elif on_progress == "yes":
# #         return "On Progress"
# #     elif for_review == "for review":
# #         return "For review"
# #     return "status"

# #     name = input("Enter reporter name:")

# #     incident_type = input("Enter incident type (lost id / room issue / lab equipment damage / bullying): ").lower()
# #     priority_type = input("Enter priority (low / medium / high): ").lower()
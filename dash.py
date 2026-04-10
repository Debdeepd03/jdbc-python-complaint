from ComplaintSeviceImpl import ComplaintServiceImpl
from ai import generate_complaint_help
service = ComplaintServiceImpl()
def dashboard():
    while True:
        print("\n1. Add Complaint")
        print("2. View Complaints")
        print("3. Update Status")
        print("4. Delete Complaint")
        print("5. AI Help")
        print("6. Exit")
        choice = int(input("Enter choice: "))
        match choice:
            case 1:
                name = input("Name: ")
                product = input("Product: ")
                issue = input("Issue: ")
                service.add_complaint({
                    "name": name,
                    "product": product,
                    "issue": issue
                })
            case 2:
                data = service.get_all_complaints()
                for d in data:
                    print(d)
            case 3:
                cid = int(input("ID: "))
                status = input("Status: ")
                service.update_status(cid, status)
            case 4:
                cid = int(input("ID: "))
                service.delete_complaint(cid)
            case 5:
                product = input("Enter product: ")
                print(generate_complaint_help(product))
            case 6:
                break
            case _:
                print("Invalid choice")
if __name__ == "__main__":
 dashboard()
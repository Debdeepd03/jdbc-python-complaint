from config import get_connection
from ComplaintException import ComplaintException

class ComplaintServiceImpl:

    def add_complaint(self, complaint):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO complaints (name, product, issue, status) VALUES(:1, :2, :3, :4)",
            (complaint['name'], complaint['product'], complaint['issue'], "OPEN")
        )
        conn.commit()
        conn.close()

    def get_all_complaints(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM complaints")
        data = cursor.fetchall()
        conn.close()
        return data

    def update_status(self, complaint_id, status):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE complaints SET status=:1 WHERE id=:2",
            (status, complaint_id)
        )
        if cursor.rowcount == 0:
            raise ComplaintException("Complaint not found")
        conn.commit()
        conn.close()

    def delete_complaint(self, complaint_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM complaints WHERE id=:1",
            (complaint_id,)
        )
        if cursor.rowcount == 0:
            raise ComplaintException("Complaint not found")
        conn.commit()
        conn.close()
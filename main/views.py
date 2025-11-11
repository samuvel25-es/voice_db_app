from django.http import JsonResponse
from main.models import CommandLog
import mysql.connector # type: ignore
from 
from django.conf import settings

@login_required # type: ignore
def process_voice(request):
    if request.method == "POST":
        transcript = request.POST.get("transcript", "").lower()
        action = "Command not recognized"
        table_html = ""

        # MySQL connection
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="sam@2005",
            database="commend_db"
        )
        cursor = db.cursor(dictionary=True)

        try:
            if "show student records" in transcript:
                cursor.execute("SELECT * FROM studentrecord;")
                rows = cursor.fetchall()
                if rows:
                    action = f"Found {len(rows)} records ✅"
                    # create HTML table
                    table_html = "<table border='1'><tr>"
                    for key in rows[0].keys():
                        table_html += f"<th>{key}</th>"
                    table_html += "</tr>"
                    for row in rows:
                        table_html += "<tr>"
                        for val in row.values():
                            table_html += f"<td>{val}</td>"
                        table_html += "</tr>"
                    table_html += "</table>"
                else:
                    action = "No records found"
            elif "insert student" in transcript:
                # Example: insert static data for demo
                cursor.execute("""
                    INSERT INTO studentrecord(Name, RegNo, Gender, DOB, Department)
                    VALUES ('Demo', '8208DEMO01', 'male', '2005-01-01', 'IT');
                """)
                db.commit()
                action = "Inserted 1 record ✅"

            # Save command log
            CommandLog.objects.create(user=request.user, command_text=transcript, result_text=action)

        except Exception as e:
            action = f"Error: {str(e)}"
        finally:
            cursor.close()
            db.close()

        return JsonResponse({"action": action, "table_html": table_html})
    return JsonResponse({"action": "Invalid request"})

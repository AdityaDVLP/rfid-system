from supabase import create_client

url = "https://dpmycuyowdcghucwzygt.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImRwbXljdXlvd2RjZ2h1Y3d6eWd0Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjQ1NjE0MzMsImV4cCI6MjA4MDEzNzQzM30.qTMJ1D8vCjQIyt3P7Qg5tofxeVt5hV0YOsodVc9iDWQ"

supabase = create_client(url, key)

data = supabase.table("rfid_logs").select("*").limit(1).execute()
print(data)

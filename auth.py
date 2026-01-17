from models import User

def get_current_user():
    # Later replace with Firebase auth
    return User(user_id="student_001", subscription="FREE")

from datetime import datetime

sessions = []
active_session = None

def start_session(language):
    global active_session

    if active_session:
        return {"error": "A session is already active"}

    active_session = {
        "language": language,
        "start_time": datetime.now()
    }

    return {"message": "Coding session started"}

def stop_session():
    global active_session

    if not active_session:
        return {"error": "No active session"}

    end_time = datetime.now()

    duration = (end_time - active_session["start_time"]).total_seconds()

    session = {
        "language": active_session["language"],
        "start_time": active_session["start_time"].strftime("%Y-%m-%d %H:%M:%S"),
        "end_time": end_time.strftime("%Y-%m-%d %H:%M:%S"),
        "duration_minutes": round(duration / 60, 2)
    }

    sessions.append(session)
    active_session = None

    return session

def get_activity():
    total_sessions = len(sessions)

    total_minutes = sum(
        session["duration_minutes"] for session in sessions
    )

    return {
        "total_sessions": total_sessions,
        "total_minutes": round(total_minutes, 2),
        "sessions": sessions
    }
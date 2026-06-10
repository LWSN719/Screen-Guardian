import time
from datetime import datetime
from plyer import notification

REMINDER_INTERVAL_SECONDS = 30

print("Screen Guardian Active")

messages = [
    "Stand up and stretch.",
    "Look away from your screen for 20 seconds.",
    "Grab some water.",
    "Check your posture.",
    "Rest your eyes for a moment.",
]

message_index = 0

while True:
    current_time = datetime.now().strftime("%I:%M:%S %p")

    current_message = messages[message_index]

    print(
        f"[{current_time}] Reminder: {current_message}",
        flush=True,
    )

    notification.notify(
        title="Screen Guardian",
        message=current_message,
        app_name="Screen Guardian",
        timeout=10,
    )

    message_index += 1

    if message_index >= len(messages):
        message_index = 0

    time.sleep(REMINDER_INTERVAL_SECONDS)
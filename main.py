"""
Live execution script for ProximityCollisionAlarm on Raspberry Pi.
"""
import time
from proximity_collision_alarm import ProximityCollisionAlarm
from proximity_collision_alarm_error import ProximityCollisionAlarmError


def main():
    print("=== ProximityCollisionAlarm (Real Hardware Mode) ===")
    print("Press Ctrl+C to stop.\n")

    alarm = ProximityCollisionAlarm()

    try:
        while True:
            try:
                #########################################
                pass # REMOVE THIS LINE
                ####### IMPLEMENT YOUR CODE HERE ########
                distance = alarm.get_distance()
                print(f"Distance: {distance:.2f} cm")

                alarm.set_buzzer(True)
                time.sleep(1)

                alarm.set_buzzer(False)
                time.sleep(1)
                #########################################
            except ProximityCollisionAlarmError as e:
                print(f"[FAULT] {e}")
            time.sleep(0.3)
    except KeyboardInterrupt:
        print("\nShutting down ProximityCollisionAlarm...")
    finally:
        alarm.cleanup()


if __name__ == "__main__":
    main()

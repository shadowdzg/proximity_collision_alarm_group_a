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

                ####### IMPLEMENT YOUR CODE HERE ########
                # Block 1: Test distance sensor
                distance = alarm.get_distance()
                print(f"Distance: {distance:.2f} cm")


                # Block 3: Automatic alarm
                alarm.update_alarm()
                print(f"Automatic Alarm ON: {alarm.alarm_on}")

                # Block 4: Silence button
                alarm.stop_alarm()
                print(f"Alarm after button: {alarm.alarm_on}")

                time.sleep(0.3)

                ############################/#############
            except ProximityCollisionAlarmError as e:
                print(f"[FAULT] {e}")
            time.sleep(0.3)
    except KeyboardInterrupt:
        print("\nShutting down ProximityCollisionAlarm...")
    finally:
        alarm.cleanup()


if __name__ == "__main__":
    main()

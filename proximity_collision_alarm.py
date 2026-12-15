try:
    import time
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO
from proximity_collision_alarm_error import ProximityCollisionAlarmError


class ProximityCollisionAlarm:
    def __init__(self):
        GPIO.setmode(GPIO.BOARD)

        GPIO.setup(7, GPIO.OUT)
        GPIO.output(7, GPIO.LOW)

        GPIO.setup(11, GPIO.IN)
        GPIO.setup(15, GPIO.OUT)
        GPIO.output(15, GPIO.LOW)
        self.alarm_on = False
        GPIO.setup(16, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
        pass

    def get_distance(self) -> float:
        GPIO.output(7, GPIO.LOW)
        time.sleep(0.06)

        GPIO.output(7, GPIO.HIGH)
        time.sleep(0.00001)
        GPIO.output(7, GPIO.LOW)

        timeout = time.time() + 0.05

        while GPIO.input(11) == GPIO.LOW:
            if time.time() > timeout:
                raise ProximityCollisionAlarmError("Echo rising edge timeout")

        pulse_start = time.time()

        timeout = time.time() + 0.05

        while GPIO.input(11) == GPIO.HIGH:
            if time.time() > timeout:
                raise ProximityCollisionAlarmError("Echo falling edge timeout")

        pulse_end = time.time()

        pulse_duration = pulse_end - pulse_start

        distance = round(pulse_duration * 34300 / 2, 2)

        if distance < 2.0 or distance > 400.0:
            raise ProximityCollisionAlarmError("Distance out of range")

        return float(distance)

    def set_buzzer(self, state: bool) -> None:
        if not isinstance(state, bool):
            raise ProximityCollisionAlarmError("Buzzer state must be a boolean")

        if state:
            GPIO.output(15, GPIO.HIGH)
        else:
            GPIO.output(15, GPIO.LOW)

        self.alarm_on = state

    def update_alarm(self) -> None:
        distance = self.get_distance()

        if distance < 20.0:
            self.set_buzzer(True)
        else:
            self.set_buzzer(False)

    def stop_alarm(self) -> None:
        if GPIO.input(16) == GPIO.HIGH:
            self.set_buzzer(False)

    def cleanup(self) -> None:
        GPIO.output(15, GPIO.LOW)
        GPIO.cleanup()
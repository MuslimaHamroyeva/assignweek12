def run_speed_calculator():
    """Calculates speed and tracks history of attempts"""
    print("===== Speed Calculator =====")
    history = []
    while True:
        distance_str = input("Enter distance in km (or 'q' to quit): ")
        if distance_str.lower() == "q":
            print("Goodbye!")
            break
        try:
            distance = float(distance_str)
            if distance < 0:
                raise ValueError("Distance cannot be negative")
            time_str = input("Enter time in hours: ")
            time = float(time_str)
            if time < 0:
                raise ValueError("Time cannot be negative")
            if time == 0.0:
                raise ZeroDivisionError("Time cannot be zero — speed would be infinite")
            speed = distance / time
        except ValueError as e:
            print(f"ValueError: {e}")
            description_str = distance_str
            result_or_none = None
            status_str = "ValueError"
            history.append((description_str, result_or_none, status_str))
        except ZeroDivisionError as z:
            print(f"ZeroDivisionError: {z}")
            description_str = f"{distance} km / {time} h"
            result_or_none = None
            status_str = "ZeroDivisionError"
            history.append((description_str, result_or_none, status_str))
        else:
            print(f"Average speed: {speed:.2f} km/h")
            description_str = f"{distance} km / {time} h"
            result_or_none = speed
            status_str = "OK"
            history.append((description_str, result_or_none, status_str))
        finally:
            print("---")
    return history
results = run_speed_calculator()
print(results)
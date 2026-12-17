import time

import clock
import console
import formats
import history
import recovery


def main():
    match = recovery.load()
    if match is None:
        settings = formats.choose()
        input("Press Enter to start the match.")
        match = clock.start(settings, time.time())
    else:
        stamp = time.time()
        for message in clock.check(match, stamp):
            print(message)
        if match["status"] in ("Running", "Paused", "Expired"):
            history.add(match, stamp, "Session recovered")
            print("Recovered saved match.")

    offset = time.time() - time.monotonic()

    def now():
        return offset + time.monotonic()

    recovery.save(match)
    if match["status"] in ("Running", "Paused", "Expired"):
        console.play(match, now)
    history.report(match)
    recovery.path.unlink()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        if recovery.path.exists():
            print("\nSession saved. Run again to recover. Running clocks continue.")
        else:
            print("\nSetup cancelled.")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Could not process the match: {error}")

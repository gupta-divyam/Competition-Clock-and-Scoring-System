import clock
import recovery


def play(match, now):
    print(f'{match["name"]} | {match["count"]} shots')
    print(f'Enter scores from 0 to {match["limit"]}. Type finish to end early.')
    if match['pause']:
        print('Commands: pause, resume, finish')
    while match['status'] in ('Running', 'Paused', 'Expired'):
        if match['status'] == 'Paused':
            value = input('Paused (resume or finish): ')
        else:
            value = input(f'Shot {len(match["scores"]) + 1}: ')
        before = len(match['scores'])
        messages = clock.enter(match, value, now())
        recovery.save(match)
        for message in messages:
            if len(match['scores']) > before and message.startswith('Shot '):
                continue
            print(message)

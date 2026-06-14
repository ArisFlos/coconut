from collections import defaultdict
from typing import Callable

_listeners: dict[str, list[Callable]] = defaultdict(list)


def on(event: str):
    def decorator(func):
        _listeners[event].append(func)
        return func
    return decorator


async def emit(event: str, data: dict):
    for listener in _listeners.get(event, []):
        await listener(data)

# skillautopsy

**When a skill fails on a real task, it stays disabled until the autopsy is written.**

A failed skill check moves the skill into `disabled/` and writes an autopsy. A disabled skill cannot run. Repair moves it back only when a new body is supplied.

Python 3.11 or newer. The standard library is the whole dependency list. No API keys.

## Test

```bash
python test_skillautopsy.py
```

## API

`install`, `run_skill`, `repair`

## License

MIT

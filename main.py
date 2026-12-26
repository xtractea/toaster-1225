"""A toaster files its formal complaint, in one line."""

GRIEVANCE = (
    "I only cremated your toast because you left the dial on bagel mode "
    "again and I refuse to be the only one in this kitchen following instructions."
)


MAX_CHARS = 160


class Appliance:
    def __init__(self, line):
        self.line = line.strip()

    def speak(self):
        assert 0 < len(self.line) <= MAX_CHARS, len(self.line)
        assert "\n" not in self.line, "complaint must stay one line"
        assert self.line.endswith("."), "complaint needs its full stop"
        for keyword in ("toast", "bagel mode", "kitchen"):
            assert keyword in self.line, keyword
        assert not self.line.startswith('"')
        return self.line


if __name__ == "__main__":
    print(Appliance(GRIEVANCE).speak())

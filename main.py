"""A toaster files its formal complaint, in one line."""

GRIEVANCE = (
    "I only cremated your toast because you left the dial on bagel mode "
    "again and I refuse to be the only one in this kitchen following instructions."
)


class Appliance:
    def __init__(self, line):
        self.line = line

    def speak(self):
        assert len(self.line) <= 160, len(self.line)
        assert "bagel mode" in self.line
        assert not self.line.startswith('"')
        return self.line


if __name__ == "__main__":
    print(Appliance(GRIEVANCE).speak())

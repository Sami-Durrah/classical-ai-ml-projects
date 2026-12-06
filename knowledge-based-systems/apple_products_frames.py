class Frame:
    def __init__(self, name, parent=None):
        self.name = name
        self.parent = parent
        self.slots = {}

    def add_slot(self, slot_name, value):
        self.slots[slot_name] = value

    def get_slot(self, slot_name):
        # Check current frame
        if slot_name in self.slots:
            return self.slots[slot_name]

        # Inherit from parent
        if self.parent:
            return self.parent.get_slot(slot_name)

        return None

    def to_dict(self):
        return {
            "name": self.name,
            "parent": self.parent.name if self.parent else None,
            "slots": self.slots
        }
    
class KnowledgeBase:
    def __init__(self):
        self.frames = {}

    def add_frame(self, frame):
        self.frames[frame.name] = frame

    def get_frame(self, name):
        return self.frames.get(name)

    def query(self, frame_name, slot_name):
        frame = self.get_frame(frame_name)
        if frame:
            return frame.get_slot(slot_name)
        return None

    def to_dict(self):
        return {
            name: frame.to_dict()
            for name, frame in self.frames.items()
        }
    


def create_product_frames():

    # Base Frame
    apple_product = Frame("AppleProduct")
    apple_product.add_slot("brand", "Apple")
    apple_product.add_slot("warranty", "1 Year Limited Warranty")
    apple_product.add_slot("support_contact", "support.apple.com")

    # iPhone Frame
    iphone = Frame("iPhone", parent=apple_product)
    iphone.add_slot("category", "Smartphone")
    iphone.add_slot("os", "iOS")

    # MacBook Frame
    macbook = Frame("MacBook", parent=apple_product)
    macbook.add_slot("category", "Laptop")
    macbook.add_slot("os", "macOS")

    # iPad Frame
    ipad = Frame("iPad", parent=apple_product)
    ipad.add_slot("category", "Tablet")
    ipad.add_slot("os", "iPadOS")

    return [apple_product, iphone, macbook, ipad]


def create_support_frames():

    support = Frame("AppleSupport")
    support.add_slot("chat_available", True)
    support.add_slot("phone_support", True)
    support.add_slot("repair_service", "Authorized Service Provider")

    iphone_support = Frame("iPhoneSupport", parent=support)
    iphone_support.add_slot("common_issues", [
        "Battery drain",
        "Screen damage",
        "Face ID not working"
    ])

    mac_support = Frame("MacSupport", parent=support)
    mac_support.add_slot("common_issues", [
        "Keyboard issues",
        "Overheating",
        "macOS crash"
    ])

    return [support, iphone_support, mac_support]


class InferenceEngine:

    @staticmethod
    def get_full_info(frame):
        info = {}
        current = frame

        while current:
            info.update(current.slots)
            current = current.parent

        return info
    
    # there is a problem that the parent overrides the child so we create a stack and traverse inheritance in reverse

    @staticmethod
    def get_full_info(frame):
        stack = []
        current = frame

        # First collect hierarchy
        while current:
            stack.append(current)
            current = current.parent

        info = {}

        # Then apply from parent → child
        for f in reversed(stack):
            info.update(f.slots)

        return info
    

import json
from pathlib import Path

def save_kb(kb, filepath):
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w") as f:
        json.dump(kb.to_dict(), f, indent=4)



def main():

    kb = KnowledgeBase()

    # Load Product Frames
    for frame in create_product_frames():
        kb.add_frame(frame)

    # Load Support Frames
    for frame in create_support_frames():
        kb.add_frame(frame)

    # Example Query
    iphone = kb.get_frame("iPhone")
    full_info = InferenceEngine.get_full_info(iphone)

    print("iPhone Knowledge:")
    for k, v in full_info.items():
        print(f"{k}: {v}")

    # Save knowledge base
    save_kb(kb, "data/apple_knowledge.json")

if __name__ == "__main__":
    main()
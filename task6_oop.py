""" Object-Oriented Python """


class Animal:
    """a. Base class with a class variable and an __init__ method."""

    species = "Unknown"  # class variable shared by all instances

    # d. Class variable that tracks how many Animal-family objects
    #    have been created (incremented by every subclass instance too).
    counter = 0

    def __init__(self, name, sound):
        """Set up instance attributes for name and sound."""
        self.name = name
        self.sound = sound
        self.__age = 0  # f. private attribute (encapsulation)
        Animal.counter += 1  # increase the shared instance counter

    def speak(self):
        """b. Print the animal's name and the sound it makes."""
        print(f"{self.name} says {self.sound}")

    # f. Getter and setter methods for the private __age attribute.
    def get_age(self):
        """Getter: return the private age value."""
        return self.__age

    def set_age(self, age):
        """Setter: update the private age value, with validation."""
        if age >= 0:
            self.__age = age
        else:
            print("Age cannot be negative; ignoring update.")


class Dog(Animal):
    """e. Subclass that extends Animal and overrides speak()."""

    species = "Dog"

    def __init__(self, name):
        # Dogs bark;
        super().__init__(name, sound="Woof")

    def speak(self):
        """Override speak() to add dog-specific behaviour."""
        print(f"{self.name} the dog barks: {self.sound}!")


def main():
    # c. Create at least two Animal objects (instances) and call speak()
    cat = Animal("Whiskers", "Meow")
    cow = Animal("Bessie", "Moo")
    print("c. Calling speak() on two Animal instances:")
    cat.speak()
    cow.speak()
    print()

    # e. Inheritance: create a Dog instance and call its overridden speak()
    dog = Dog("Rex")
    print("e. Inheritance - Dog overrides speak():")
    dog.speak()
    print()

    # d. Class variable counter tracking total instances created
    print("d. Total Animal-family instances created:", Animal.counter)
    print()

    # f. Encapsulation: use getter/setter instead of touching __age
    print("f. Encapsulation with getter/setter for private age:")
    dog.set_age(3)
    print("   dog.get_age() ->", dog.get_age())
    dog.set_age(-5)  # invalid, setter should reject this


if __name__ == "__main__":
    main()

"""
math_base.py
============================================================

Foundational mathematical objects and structures.

Classes:
    MathematicalObject
    Element
    Set
    Relation
    Function
    Operator
    UnaryOperator
    BinaryOperator
    NaryOperator

The module provides the foundational object-oriented
infrastructure for an axiomatic mathematics framework.

Finite sets are implemented computationally. Symbolic and
infinite mathematical sets will be implemented separately.

============================================================
"""

from abc import ABC, abstractmethod
from typing import Any, Callable, Iterable, Optional

# ============================================================
# 1. MATHEMATICAL OBJECT
# ============================================================

class MathematicalObject(ABC):
    """
    Abstract base class for mathematical objects.

    All mathematical entities should inherit from this class.
    """

    @abstractmethod
    def __repr__(self) -> str:
        pass


# ============================================================
# 2. ELEMENT
# ============================================================

class Element(MathematicalObject):
    """
    Represents an element of a mathematical domain or set.
    """

    def __init__(self, value: Any, domain=None):

        self.value = value
        self.domain = domain

    def __repr__(self):
        return repr(self.value)

    def __eq__(self, other):

        if isinstance(other, Element):
            return self.value == other.value

        return self.value == other

    def __hash__(self):
        return hash(self.value)


# ============================================================
# 3. SET
# ============================================================

class Set(MathematicalObject):
    """
    Represents a finite mathematical set.

    Attributes:
        elements: Immutable collection of set elements.

    Operations:
        contains()
        subset_of()
        proper_subset_of()
        superset_of()
        equals()
        union()
        intersection()
        difference()
        symmetric_difference()
        complement()
        cartesian_product()

    Operators:
        |  Union
        &  Intersection
        -  Difference
        ^  Symmetric difference
        <= Subset
        <  Proper subset
        >= Superset
        == Equality
        in Membership
    """

    def __init__(self, elements: Optional[Iterable] = None):

        self.elements = frozenset(
            elements if elements is not None else ()
        )

    # --------------------------------------------------------
    # REPRESENTATION
    # --------------------------------------------------------

    def __repr__(self):

        if not self.elements:
            return "∅"

        return "{" + ", ".join(
            repr(x) for x in self.elements
        ) + "}"

    def __len__(self):
        return len(self.elements)

    def __iter__(self):
        return iter(self.elements)

    # --------------------------------------------------------
    # MEMBERSHIP
    # --------------------------------------------------------

    def contains(self, element) -> bool:

        return element in self.elements

    def __contains__(self, element):

        return self.contains(element)

    # --------------------------------------------------------
    # SET RELATIONSHIPS
    # --------------------------------------------------------

    @staticmethod
    def _validate_set(other):

        if not isinstance(other, Set):

            raise TypeError(
                "Operation requires a mathematical Set."
            )

    def subset_of(self, other) -> bool:

        self._validate_set(other)

        return self.elements.issubset(other.elements)

    def proper_subset_of(self, other) -> bool:

        self._validate_set(other)

        return self.elements < other.elements

    def superset_of(self, other) -> bool:

        self._validate_set(other)

        return self.elements.issuperset(other.elements)

    def proper_superset_of(self, other) -> bool:

        self._validate_set(other)

        return self.elements > other.elements

    def equals(self, other) -> bool:

        if not isinstance(other, Set):
            return False

        return self.elements == other.elements

    # --------------------------------------------------------
    # SET OPERATIONS
    # --------------------------------------------------------

    def union(self, other):

        self._validate_set(other)

        return Set(
            self.elements | other.elements
        )

    def intersection(self, other):

        self._validate_set(other)

        return Set(
            self.elements & other.elements
        )

    def difference(self, other):

        self._validate_set(other)

        return Set(
            self.elements - other.elements
        )

    def symmetric_difference(self, other):

        self._validate_set(other)

        return Set(
            self.elements ^ other.elements
        )

    def complement(self, universe):

        self._validate_set(universe)

        return universe.difference(self)

    def cartesian_product(self, other):

        self._validate_set(other)

        return Set(
            (a, b)
            for a in self.elements
            for b in other.elements
        )

    # --------------------------------------------------------
    # PYTHON OPERATOR OVERLOADING
    # --------------------------------------------------------

    def __or__(self, other):

        return self.union(other)

    def __and__(self, other):

        return self.intersection(other)

    def __sub__(self, other):

        return self.difference(other)

    def __xor__(self, other):

        return self.symmetric_difference(other)

    def __le__(self, other):

        return self.subset_of(other)

    def __lt__(self, other):

        return self.proper_subset_of(other)

    def __ge__(self, other):

        return self.superset_of(other)

    def __gt__(self, other):

        return self.proper_superset_of(other)

    def __eq__(self, other):

        return self.equals(other)

    def __hash__(self):

        return hash(self.elements)


# ============================================================
# 4. RELATION
# ============================================================

class Relation(MathematicalObject):
    """
    Represents a mathematical relation R from A to B.

    A relation is a subset of the Cartesian product:

        R ⊆ A × B

    Attributes:
        domain
        codomain
        pairs
    """

    def __init__(
        self,
        domain: Set,
        codomain: Set,
        pairs: Iterable
    ):

        Set._validate_set(domain)
        Set._validate_set(codomain)

        self.domain = domain
        self.codomain = codomain

        self.pairs = frozenset(pairs)

        for pair in self.pairs:

            if not isinstance(pair, tuple) or len(pair) != 2:

                raise TypeError(
                    "Relation elements must be ordered pairs."
                )

            a, b = pair

            if a not in domain:
                raise ValueError(
                    f"{a!r} is not in the relation domain."
                )

            if b not in codomain:
                raise ValueError(
                    f"{b!r} is not in the relation codomain."
                )

    def relates(self, a, b):

        return (a, b) in self.pairs

    def __contains__(self, pair):

        return pair in self.pairs

    def __repr__(self):

        return f"Relation({self.pairs!r})"


# ============================================================
# 5. FUNCTION
# ============================================================

class Function(MathematicalObject):
    """
    Represents a mathematical function:

        f: A -> B

    Every element of A must map to exactly one element of B.

    Attributes:
        domain
        codomain
        mapping

    Methods:
        apply()
        image()
        preimage()
    """

    def __init__(
        self,
        domain: Set,
        codomain: Set,
        mapping: Callable,
        name: Optional[str] = None
    ):

        Set._validate_set(domain)
        Set._validate_set(codomain)

        if not callable(mapping):

            raise TypeError(
                "Function mapping must be callable."
            )

        self.domain = domain
        self.codomain = codomain
        self.mapping = mapping
        self.name = name or "f"

    def apply(self, element):

        if element not in self.domain:

            raise ValueError(
                "Input is outside the function domain."
            )

        result = self.mapping(element)

        if result not in self.codomain:

            raise ValueError(
                "Function output is outside the codomain."
            )

        return result

    def __call__(self, element):

        return self.apply(element)

    def image(self):

        return Set(
            self.apply(x) for x in self.domain
        )

    def preimage(self, subset: Set):

        Set._validate_set(subset)

        if not subset.subset_of(self.codomain):

            raise ValueError(
                "Preimage subset must belong to the codomain."
            )

        return Set(
            x for x in self.domain
            if self.apply(x) in subset
        )

    def __repr__(self):

        return f"Function({self.name}: {self.domain} -> {self.codomain})"


# ============================================================
# 6. OPERATOR
# ============================================================

class Operator(MathematicalObject, ABC):
    """
    Abstract mathematical operator.

    An operator applies a mathematical operation to operands.
    """

    def __init__(
        self,
        name: str,
        symbol: str
    ):

        self.name = name
        self.symbol = symbol

    @abstractmethod
    def apply(self, *operands):
        pass

    def __call__(self, *operands):

        return self.apply(*operands)

    def __repr__(self):

        return f"Operator({self.symbol})"


# ============================================================
# 7. UNARY OPERATOR
# ============================================================

class UnaryOperator(Operator):
    """
    Operator accepting exactly one operand.
    """

    def __init__(
        self,
        name: str,
        symbol: str,
        operation: Callable
    ):

        super().__init__(name, symbol)

        if not callable(operation):

            raise TypeError(
                "Operation must be callable."
            )

        self.operation = operation

    def apply(self, operand):

        return self.operation(operand)


# ============================================================
# 8. BINARY OPERATOR
# ============================================================

class BinaryOperator(Operator):
    """
    Operator accepting exactly two operands.
    """

    def __init__(
        self,
        name: str,
        symbol: str,
        operation: Callable
    ):

        super().__init__(name, symbol)

        if not callable(operation):

            raise TypeError(
                "Operation must be callable."
            )

        self.operation = operation

    def apply(self, left, right):

        return self.operation(left, right)


# ============================================================
# 9. N-ARY OPERATOR
# ============================================================

class NaryOperator(Operator):
    """
    Operator accepting an arbitrary number of operands.
    """

    def __init__(
        self,
        name: str,
        symbol: str,
        operation: Callable
    ):

        super().__init__(name, symbol)

        if not callable(operation):

            raise TypeError(
                "Operation must be callable."
            )

        self.operation = operation

    def apply(self, *operands):

        return self.operation(*operands)


# ============================================================
# 10. STANDARD SET OPERATORS
# ============================================================

UNION = BinaryOperator(
    name="Union",
    symbol="U",
    operation=lambda a, b: a.union(b)
)

INTERSECTION = BinaryOperator(
    name="Intersection",
    symbol="∩",
    operation=lambda a, b: a.intersection(b)
)

SET_DIFFERENCE = BinaryOperator(
    name="Set Difference",
    symbol="\\",
    operation=lambda a, b: a.difference(b)
)

SYMMETRIC_DIFFERENCE = BinaryOperator(
    name="Symmetric Difference",
    symbol="△",
    operation=lambda a, b: a.symmetric_difference(b)
)


# ============================================================
# 11. STANDARD NUMERICAL OPERATORS
# ============================================================

ADDITION = BinaryOperator(
    name="Addition",
    symbol="+",
    operation=lambda a, b: a + b
)

SUBTRACTION = BinaryOperator(
    name="Subtraction",
    symbol="-",
    operation=lambda a, b: a - b
)

MULTIPLICATION = BinaryOperator(
    name="Multiplication",
    symbol="x",
    operation=lambda a, b: a * b
)

DIVISION = BinaryOperator(
    name="Division",
    symbol="÷",
    operation=lambda a, b: a / b
)

NEGATION = UnaryOperator(
    name="Negation",
    symbol="-",
    operation=lambda a: -a
)


# ============================================================
# 12. STANDARD MATHEMATICAL CONSTANTS
# ============================================================

EMPTY_SET = Set()


# ============================================================
# END OF MATH_BASE.PY
# ============================================================

if __name__ == "__main__":
    pass
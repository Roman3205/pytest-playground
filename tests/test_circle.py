import math
import pytest
import source.shape as shape

class TestCircle:
    def setup_method(self, method):
        self.circle = shape.Circle(10)

    def test_area(self):
        assert self.circle.area() == math.pi * self.circle.radius ** 2

    def teardown_method(self, method):
        del self.circle

    def test_perimeter(self):
        result = self.circle.perimeter()
        assert result == 2*math.pi*self.circle.radius

    def test_radius(self):
        pass
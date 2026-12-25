import unittest

from shop import calc_price, apply_discount, is_valid_email, Cart


class TestCalcPrice(unittest.TestCase):

    def test_normal_calculation(self):
        self.assertEqual(calc_price(100, 2), 200)

    def test_fractional_price(self):
        self.assertEqual(calc_price(10.50, 3), 31.50)

    def test_rounding(self):
        self.assertEqual(calc_price(1.111, 3), 3.33)

    def test_zero_price(self):
        self.assertEqual(calc_price(0, 5), 0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calc_price(-10, 2)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            calc_price(10, 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calc_price(10, -2)


class TestApplyDiscount(unittest.TestCase):

    def test_no_discount(self):
        self.assertEqual(apply_discount(100, 0), 100)

    def test_ten_percent_discount(self):
        self.assertEqual(apply_discount(100, 10), 90)

    def test_fifty_percent_discount(self):
        self.assertEqual(apply_discount(200, 50), 100)

    def test_hundred_percent_discount(self):
        self.assertEqual(apply_discount(100, 100), 0)

    def test_fractional_result(self):
        self.assertEqual(apply_discount(99.99, 15), 84.99)

    def test_zero_total(self):
        self.assertEqual(apply_discount(0, 50), 0)

    def test_negative_total(self):
        with self.assertRaises(ValueError):
            apply_discount(-100, 10)

    def test_negative_discount(self):
        with self.assertRaises(ValueError):
            apply_discount(100, -1)

    def test_discount_over_100(self):
        with self.assertRaises(ValueError):
            apply_discount(100, 101)


class TestIsValidEmail(unittest.TestCase):

    def test_valid_email(self):
        self.assertTrue(is_valid_email("test@example.com"))

    def test_valid_email_with_subdomain(self):
        self.assertTrue(is_valid_email("user@mail.example.com"))

    def test_email_without_at(self):
        self.assertFalse(is_valid_email("testexample.com"))

    def test_email_without_domain(self):
        self.assertFalse(is_valid_email("test@"))

    def test_email_without_local_part(self):
        self.assertFalse(is_valid_email("@example.com"))

    def test_email_without_dot_in_domain(self):
        self.assertFalse(is_valid_email("test@example"))

    def test_email_with_space(self):
        self.assertFalse(is_valid_email("test user@example.com"))

    def test_email_with_multiple_at(self):
        self.assertFalse(is_valid_email("test@@example.com"))

    def test_domain_starts_with_dot(self):
        self.assertFalse(is_valid_email("test@.example.com"))

    def test_domain_ends_with_dot(self):
        self.assertFalse(is_valid_email("test@example.com."))

    def test_empty_email(self):
        self.assertFalse(is_valid_email(""))

    def test_non_string_email(self):
        self.assertFalse(is_valid_email(None))


class TestCart(unittest.TestCase):

    def setUp(self):
        self.cart = Cart()

    def test_cart_is_empty_initially(self):
        self.assertTrue(self.cart.is_empty())

    def test_add_product(self):
        self.cart.add("Телефон", 1)
        self.assertEqual(self.cart.items["Телефон"], 1)

    def test_add_product_with_quantity(self):
        self.cart.add("Ноутбук", 3)
        self.assertEqual(self.cart.items["Ноутбук"], 3)

    def test_add_product_default_quantity(self):
        self.cart.add("Мышка")
        self.assertEqual(self.cart.items["Мышка"], 1)

    def test_add_same_product_twice(self):
        self.cart.add("Телефон", 2)
        self.cart.add("Телефон", 3)
        self.assertEqual(self.cart.items["Телефон"], 5)

    def test_add_empty_name(self):
        with self.assertRaises(ValueError):
            self.cart.add("")

    def test_add_name_with_spaces(self):
        with self.assertRaises(ValueError):
            self.cart.add("   ")

    def test_add_zero_quantity(self):
        with self.assertRaises(ValueError):
            self.cart.add("Телефон", 0)

    def test_add_negative_quantity(self):
        with self.assertRaises(ValueError):
            self.cart.add("Телефон", -1)

    def test_remove_product(self):
        self.cart.add("Телефон", 3)
        self.cart.remove("Телефон", 1)
        self.assertEqual(self.cart.items["Телефон"], 2)

    def test_remove_default_quantity(self):
        self.cart.add("Телефон", 3)
        self.cart.remove("Телефон")
        self.assertEqual(self.cart.items["Телефон"], 2)

    def test_remove_entire_product(self):
        self.cart.add("Телефон", 2)
        self.cart.remove("Телефон", 2)
        self.assertNotIn("Телефон", self.cart.items)

    def test_remove_nonexistent_product(self):
        with self.assertRaises(KeyError):
            self.cart.remove("Телефон")

    def test_remove_too_many_products(self):
        self.cart.add("Телефон", 2)
        with self.assertRaises(ValueError):
            self.cart.remove("Телефон", 3)

    def test_remove_zero_quantity(self):
        self.cart.add("Телефон", 2)
        with self.assertRaises(ValueError):
            self.cart.remove("Телефон", 0)

    def test_remove_negative_quantity(self):
        self.cart.add("Телефон", 2)
        with self.assertRaises(ValueError):
            self.cart.remove("Телефон", -1)

    def test_total_items(self):
        self.cart.add("Телефон", 2)
        self.cart.add("Ноутбук", 3)
        self.assertEqual(self.cart.total_items(), 5)

    def test_total_items_empty_cart(self):
        self.assertEqual(self.cart.total_items(), 0)

    def test_is_empty_after_adding(self):
        self.cart.add("Телефон")
        self.assertFalse(self.cart.is_empty())

    def test_is_empty_after_removing_all(self):
        self.cart.add("Телефон", 2)
        self.cart.remove("Телефон", 2)
        self.assertTrue(self.cart.is_empty())
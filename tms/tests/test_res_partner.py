from dateutil.relativedelta import relativedelta

from odoo import fields
from odoo.tests.common import TransactionCase


class TestResPartner(TransactionCase):
    def setUp(self):
        super().setUp()

        self.stage = self.env["tms.stage"].create(
            {
                "name": "Test Stage",
                "stage_type": "driver",
                "sequence": 1,
            }
        )

        self.driver = self.env["res.partner"].create(
            {
                "name": "Test Driver",
                "tms_type": "driver",
                "birthdate_date": fields.Date.today() - relativedelta(years=30),
                "gender": "male",
                "tms_is_external": True,
                "tms_driver_type": "terrestrial",
                "tms_driver_license_number": "ABC123456",
                "tms_driver_license_type": "B",
                "tms_distance_traveled": 1000,
                "tms_distance_traveled_uom": "km",
                "tms_driving_experience_years": 5,
            }
        )

        self.location = self.env["res.partner"].create(
            {
                "name": "Test Location",
                "tms_type": "location",
                "tms_location_type": "terrestrial",
            }
        )

    def test_driver_creation(self):
        self.assertTrue(self.driver, "Driver wasn't created successfully")
        self.assertEqual(
            self.driver.name, "Test Driver", "Driver name should be 'Test Driver'"
        )
        self.assertEqual(self.driver.age, 30, "Driver age should be 30")
        self.assertEqual(self.driver.gender, "male", "Driver gender should be 'male'")
        self.assertTrue(
            self.driver.tms_is_external, "Driver should be marked as external"
        )
        self.assertEqual(
            self.driver.tms_driver_type,
            "terrestrial",
            "Driver type should be 'terrestrial'",
        )
        self.assertEqual(
            self.driver.tms_driver_license_number,
            "ABC123456",
            "Driver license number should be 'ABC123456'",
        )
        self.assertEqual(
            self.driver.tms_driver_license_type,
            "B",
            "Driver license type should be 'B'",
        )
        self.assertEqual(
            self.driver.tms_distance_traveled, 1000, "Distance traveled should be 1000"
        )
        self.assertEqual(
            self.driver.tms_driving_experience_years,
            5,
            "Driving experience years should be 5",
        )
        self.assertTrue(
            self.driver.tms_stage_id, "Driver stage should be correctly assigned"
        )

    def test_location_creation(self):
        self.assertTrue(self.location, "Location wasn't created successfully")
        self.assertEqual(
            self.location.name,
            "Test Location",
            "Location name should be 'Test Location'",
        )
        self.assertEqual(
            self.location.tms_location_type,
            "terrestrial",
            "Location type should be 'terrestrial'",
        )

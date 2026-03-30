import unittest
from kalium.modules.extract.fetch_data import fetchExternalData

class TestFetchData(unittest.TestCase):
    def test_fetch_external_data_returns_list(self):
        
        data = fetchExternalData()
        self.assertIsInstance(data, list)

    def test_fetch_external_data_records_have_required_keys(self):
        
        data = fetchExternalData()
        for record in data:
            self.assertIsInstance(record, dict)
            self.assertIn("id", record)
            self.assertIn("source", record)
            self.assertIn("data", record)

    def test_fetch_external_data_nested_data_keys(self):
        
        data = fetchExternalData()
        for record in data:
            inner_data = record["data"]
            self.assertIsInstance(inner_data, dict)
            
            
            if record["source"] == "client":
                self.assertIn("name", inner_data)
                self.assertIn("email", inner_data)
                self.assertIn("phone", inner_data)
                self.assertIn("address", inner_data)
            elif record["source"] == "inventory":
                self.assertIn("product_id", inner_data)
                self.assertIn("name", inner_data)
                self.assertIn("stock", inner_data)
                self.assertIn("price", inner_data)

if __name__ == '__main__':
    unittest.main()

from selenium import webdriver
from django.test import LiveServerTestCase
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class NewVisitorTest(LiveServerTestCase):
    def test_layout_and_styling(self):
     self.browser.set_window_size(1024, 768)
     self.browser.get(self.live_server_url)

     inputbox = self.browser.find_element(By.ID, 'id_new_item')
     self.assertAlmostEqual(
        inputbox.location['x'] + inputbox.size['width'] / 2,
        512,
        delta=10
    )

     inputbox.send_keys('testing layout')
     inputbox.send_keys(Keys.ENTER)
     self.wait_for_row_in_list_table('1: testing layout')

     inputbox = self.browser.find_element(By.ID, 'id_new_item')
     self.assertAlmostEqual(
        inputbox.location['x'] + inputbox.size['width'] / 2,
        512,
        delta=10
    )
    def setUp(self):
        self.browser = webdriver.Edge()
    def tearDown(self):
        self.browser.quit()
    def wait_for_row_in_list_table(self, row_text):
        MAX_WAIT = 10
        start_time = time.time()
        while True:
            try:
                table = self.browser.find_element_by_id('id_list_table')
                rows = table.find_elements_by_tag_name('tr')
                self.assertIn(row_text, [row.text for row in rows])
                return
            except Exception:
                if time.time() - start_time > MAX_WAIT:
                    raise
                time.sleep(0.5)
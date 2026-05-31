from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import WebDriverException
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
import time
import os
MAX_WAIT=10
class NewVisitorTest(StaticLiveServerTestCase):

    def setUp(self):
        self.browser = webdriver.Chrome()
        staging_server = os.environ.get('REAL_SERVER')
        if staging_server:
            self.live_server_url = 'http://' + staging_server
class NewVisitorTest(StaticLiveServerTestCase):
    def test_layout_and_styling(self):
     self.browser.set_window_size(1024, 768)
     self.browser.get(self.live_server_url)

     inputbox = self.browser.find_element(By.ID, 'id_new_item')
     self.assertAlmostEqual(
        inputbox.location['x'] + inputbox.size['width'] / 2,
        512,
        delta=15
    )

     inputbox.send_keys('testing layout')
     inputbox.send_keys(Keys.ENTER)
     self.wait_for_row_in_list_table('1: testing layout')

     inputbox = self.browser.find_element(By.ID, 'id_new_item')
     self.assertAlmostEqual(
        inputbox.location['x'] + inputbox.size['width'] / 2,
        512,
        delta=15
    )
    def setUp(self):
        self.browser = webdriver.Edge()
    def tearDown(self):
        self.browser.quit()
    def wait_for_row_in_list_table(self, row_text):
        start_time = time.time()

        while True:
          try:
            table = self.browser.find_element(By.ID, 'id_list_table')
            rows = table.find_elements(By.TAG_NAME, 'tr')
            self.assertIn(row_text, [row.text for row in rows])
            return
          except (AssertionError, WebDriverException):
             if time.time() - start_time > MAX_WAIT:
                raise
             time.sleep(0.5)
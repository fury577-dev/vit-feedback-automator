#!/usr/bin/env python3
"""
VIT Chennai - Automatic Course Feedback Utility
Created by Azeem Akhtar (fury577)
-----------------------------------------------
A lightweight automation tool to expedite the end-semester 
feedback process on the VTOP portal.
"""

import os
import sys
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException
import choice from random
# --- Color Definitions ---
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
END = "\033[0m"

## --- Multiple Feedback texts ---
feedback_text_arr = [
    "The course delivery was excellent and the faculty was very helpful in resolving doubts.",
    "The sessions were well-structured and the instructor explained every concept clearly.",
    "The teaching quality was very good, and all my questions were answered patiently.",
    "The faculty made complex topics easy to understand with practical examples.",
    "The course content was informative and the instructor was highly supportive throughout.",
    "The classes were engaging and the faculty ensured everyone could follow along easily.",
    "The instructor demonstrated strong subject knowledge and clarified doubts effectively.",
    "The learning experience was smooth, and the faculty provided excellent guidance.",
    "The course was organized very well, and the trainer was approachable and knowledgeable.",
    "The faculty maintained a clear pace in teaching and addressed concerns promptly.",
    "The explanations were detailed and easy to grasp, making the course very useful.",
    "The instructor was attentive and made sure all students understood the material.",
    "The course was highly interactive and the faculty encouraged active participation.",
    "The trainer explained concepts in a simple manner and was always ready to help.",
    "The faculty created a positive learning environment and resolved doubts efficiently.",
    "The course materials were clear and the instructor delivered the lessons effectively.",
    "The sessions were insightful and the faculty provided strong academic support.",
    "The teaching approach was practical and the instructor handled queries very well.",
    "The faculty was professional, knowledgeable, and very supportive during the course.",
    "The overall course experience was excellent, with clear instruction and timely doubt resolution."

]

class VITFeedbackBot:
    def __init__(self):
        self.url = "https://vtopregcc.vit.ac.in/endfeedback/"
        self.driver_path = "/usr/bin/chromedriver"
        self.driver = None

    def setup(self):
        print(f"{BOLD}[*]{END} Initializing secure Chromium instance...")
        options = Options()
        options.add_argument("--start-maximized")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        try:
            service = Service(self.driver_path)
            self.driver = webdriver.Chrome(service=service, options=options)
        except WebDriverException as e:
            print(f"{RED}[!] Error starting ChromeDriver: {e}{END}")
            sys.exit(1)

    def fill_form(self):
        print(f"{YELLOW}[>]{END} Analyzing form structure...")
        try:
            # 1. Handle Radio Buttons (Ratings)
            # We target Value '5' (Excellent) which is standard for VIT
            radios = self.driver.find_elements(By.XPATH, "//input[@type='radio' and @value='5']")
            
            if not radios:
                # Fallback to first option if value 5 isn't found
                print(f"{YELLOW}[!] Precise ratings not found. Selecting first available options...{END}")
                names = set()
                all_radios = self.driver.find_elements(By.XPATH, "//input[@type='radio']")
                for r in all_radios:
                    names.add(r.get_attribute("name"))
                
                for name in names:
                    if name:
                        self.driver.find_element(By.XPATH, f"(//input[@name='{name}'])[1]").click()
                        time.sleep(0.1) # Human-like delay
            else:
                print(f"{GREEN}[+]{END} Found {len(radios)} metrics. Applying 'Excellent' ratings...")
                for radio in radios:
                    if not radio.is_selected():
                        self.driver.execute_script("arguments[0].click();", radio)
                        time.sleep(0.05)

            # 2. Handle Feedback Textareas
            textareas = self.driver.find_elements(By.TAG_NAME, "textarea")
            feedback_text = choice(feedback_text_arr) 
            if textareas:
                print(f"{GREEN}[+]{END} Writing qualitative feedback...")
                for area in textareas:
                    area.clear()
                    area.send_keys(feedback_text)

            print(f"\n{GREEN}{BOLD}SUCCESS:{END} Form filled. Please review and click {BOLD}Submit{END} manually.")
            
        except Exception as e:
            print(f"{RED}[!] Automation interrupted: {e}{END}")

    def run(self):
        self.setup()
        self.driver.get(self.url)
        
        print("\n" + "═"*60)
        print(f"{BOLD}VIT CHENNAI FEEDBACK AUTOMATOR{END}")
        print("═"*60)
        print(f"1. {BOLD}Log in{END} to VTOP manually.")
        print(f"2. Navigate to a specific {BOLD}Post Feedback{END} page.")
        print(f"3. Return here and type {GREEN}'run'{END} to automate the form.")
        print("═"*60)

        while True:
            cmd = input(f"\n{BOLD}Command (run/exit):{END} ").lower().strip()
            if cmd == "run":
                self.fill_form()
            elif cmd == "exit":
                print("Exiting...")
                break
            else:
                print(f"{RED}Unknown command.{END}")

        self.driver.quit()

if __name__ == "__main__":
    bot = VITFeedbackBot()
    bot.run()

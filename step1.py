import csv
import os
from datetime import datetime
from collections import defaultdict

CSV_FILE = "expenses.csv"
HEADERS = ["id", "date", "category", "description", "amount", "payment_method"]
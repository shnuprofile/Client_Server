# Example Python Code to Insert a Document 
import pymongo
from pymongo import MongoClient 
from bson.objectid import ObjectId 
import os

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password, host, port, db, col): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = username 
        PASS = password 
        HOST = os.getenv("MONGO_HOST", "localhost")
        PORT = int(os.getenv("MONGO_PORT", "27017"))
        DB   = os.getenv("MONGO_DB", "aac")
        COL  = os.getenv("MONGO_COL", "animals")
        print(type(PORT), PORT)
        print(type(HOST), HOST)
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 
        print('connected to '+str(self.client))

    # Create a method to return the next available record number for use in the create method
    def get_next_record_number(self):
        result = self.collection.find().sort("rec_num", pymongo.DESCENDING).limit(1)
        if result:
            return result[0]["rec_num"] + 1
        else:
            return 1

    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        """
        Create method that inserts a document into a specified MongoDB database and collection
        Args: 
            argument to function should be the key/value lookup pair to use with the MongoDB driver find API call.
        Return: 
            “True” if successful insert, else “False”.
        """
        print('read function started')
        if data is None or not isinstance(data, dict) or len(data) == 0: 
            return False
        try:
            data["rec_num"] = self.get_next_record_number()
            result = self.collection.insert_one(data)
            return result.acknowledged         
        except Exception as e:
            return False

    # Create method to implement the R in CRUD.
    def read(self, query):
        """
        Read method that queries for document(s) from a specified MongoDB database and specified collection
        Args: 
            arguments to function should be the key/value lookup pair to use with the MongoDB driver find API call.
        Return: 
            result in a list if the command is successful, else an empty list.
        """
        if query is None or not isinstance(query, dict): 
            return []
        try:
            result = self.database.animals.find(query)             
            return list(result) 
        except Exception as e:
            return []

    # Method to implement the U in CRUD.
    def update(self, query, new_values):
        """
        Update method that queries for and changes document(s) from a specified MongoDB database and specified collection
        Args:
            arguments to function should be the key/value lookup pair to use with the MongoDB driver Find API call. The last argument to function will be a set of key/value pairs in the data type acceptable to the MongoDB driver update_one() or update_many() API call.
        Return:
        The number of objects modified in the collection.      
        """
        if query is None or not isinstance(query, dict) or new_values is None or not isinstance(new_values, dict): 
            return 0
        try:
            result = self.collection.update_many(query, {'$set': new_values})             
            return result.modified_count 
        except Exception as e:
            return 0
        
    # Method to implement the D in CRUD.
    def delete(self, query):
        """
        Delete method that queries for and removes document(s) from a specified MongoDB database and specified collection
        Args:
            arguments to function should be the key/value lookup pair to use with the MongoDB driver find API call.
        Return:
            The number of objects removed from the collection.
        """
        if query is None or not isinstance(query, dict): 
            return 0
        try:
            result = self.collection.delete_many(query)             
            return result.deleted_count 
        except Exception as e:
            return 0

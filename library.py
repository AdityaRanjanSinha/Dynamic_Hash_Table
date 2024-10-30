import hash_table as ht
from dynamic_hash_table import DynamicHashSet , DynamicHashMap
from hash_table import HashSet , HashMap

class DigitalLibrary:
    # DO NOT CHANGE FUNCTIONS IN THIS BASE CLASS
    def __init__(self):
        pass
    
    def distinct_words(self, book_title):
        pass
    
    def count_distinct_words(self, book_title):
        pass
    
    def search_keyword(self, keyword):
        pass
    
    def print_books(self):
        pass

class Book:
    def __init__(self ,book_title , text):
        self.title = book_title
        self.text = text
        self.n = len(text)

def comp1(str1 , str2):
    return str1 > str2

def comp2(book1 , book2):
    return book1.title > book2.title
    
class MuskLibrary(DigitalLibrary):
    # IMPLEMENT ALL FUNCTIONS HERE
    def __init__(self, book_titles, texts):
        self.lst = []
        for i in range(len(book_titles)):
            copy = texts[i][0:len(texts[i])]
            self.mergesort(copy ,comp1 , 0 , len(copy) - 1)
            req_list = self.helper(copy)
            book = Book(book_titles[i] , req_list)
            self.lst.append(book)
        self.mergesort(self.lst , comp2 , 0 , len(self.lst) - 1)

    def helper(self , lst):
        temp = []
        for i in range(len(lst)):
            if i==0 or lst[i] != lst[i-1]:
                temp.append(lst[i])
        return temp

    def mergesort(self , lst , mycomp , start , end):
        if start == end:
            return
        mid = (start + end) // 2
        self.mergesort(lst , mycomp , start , mid)
        self.mergesort(lst , mycomp , mid+1 , end)
        self.merge(lst , mycomp , start , end)

    def merge(self , lst , mycomp , start , end):
        mid = (start + end) // 2
        temp = []
        left_index = start
        right_index = mid + 1
        while left_index <= mid and right_index <= end:
            if mycomp(lst[left_index] , lst[right_index]) == 0:
                temp.append(lst[left_index])
                left_index += 1
            else:
                temp.append(lst[right_index])
                right_index += 1
        while left_index <= mid:
            temp.append(lst[left_index])
            left_index += 1
        while right_index <= end:
            temp.append(lst[right_index])
            right_index += 1
        for i in range(len(temp)):
            lst[start] = temp[i]
            start += 1

        
    
    def distinct_words(self, book_title):
        start = 0
        end = len(self.lst)-1
        while start <= end:
            mid = (start+end)//2
            if self.lst[mid].title == book_title:
                break
            elif self.lst[mid].title < book_title:
                start = mid + 1
            else:
                end = mid - 1
        return self.lst[mid].text

    def count_distinct_words(self, book_title):
        start = 0
        end = len(self.lst)-1
        while start <= end:
            mid = (start+end)//2
            if self.lst[mid].title == book_title:
                break
            elif self.lst[mid].title < book_title:
                start = mid + 1
            else:
                end = mid - 1
        return self.lst[mid].n
    
    def search_keyword(self, keyword):
        ans = []
        for i in range(len(self.lst)):
            book = self.lst[i]
            req_list = book.text
            start = 0
            end = len(req_list) - 1
            while start <= end:
                mid = (start + end) // 2
                if req_list[mid] == keyword:
                    ans.append(book.title)
                    break
                elif req_list[mid] < keyword:
                    start = mid + 1
                else:
                    end = mid - 1
        return ans
    
    def print_books(self):
        ans = ""
        for i in range(len(self.lst)):
            str1 = " | ".join(self.lst[i].text)
            str2 = self.lst[i].title + ": " + str1
            ans += str2
            ans += '\n'
        print(ans)
    
        
        

class JGBLibrary(DigitalLibrary):
    # IMPLEMENT ALL FUNCTIONS HERE
    def __init__(self, name, params):
        '''
        name    : "Jobs", "Gates" or "Bezos"
        params  : Parameters needed for the Hash Table:
            z is the parameter for polynomial accumulation hash
            Use (mod table_size) for compression function
            
            Jobs    -> (z, initial_table_size)
            Gates   -> (z, initial_table_size)
            Bezos   -> (z1, z2, c2, initial_table_size)
                z1 for first hash function
                z2 for second hash function (step size)
                Compression function for second hash: mod c2
        '''
        self.name = name
        self.params = params
        self.collision_type = ""
        if name == "Jobs":
            self.collision_type = "Chain"
        elif name == "Gates":
            self.collision_type = "Linear"
        else:
            self.collision_type = "Double"
        self.hash_book = HashMap(self.collision_type , params)
        self.book_lst = []
    
    def add_book(self, book_title, text):
        self.book_lst.append(book_title)
        hash_lst = HashSet(self.collision_type , self.params)
        for texts in text:
            hash_lst.insert(texts)

        tup = (book_title , hash_lst)
        
        self.hash_book.insert(tup)

    
    def distinct_words(self, book_title):
        hash_lst = self.hash_book.find(book_title)
        ans = []
        for slot in hash_lst.table:
            if isinstance(slot, list):
                for items in slot:
                    ans.append(items[0]) 
            else:
                if slot is not None:
                    ans.append(slot[0])  
        return ans
    
    def count_distinct_words(self, book_title):
        hash_lst = self.hash_book.find(book_title)
        return hash_lst.size
    
    def search_keyword(self, keyword):
        ans = []
        for book in self.book_lst:
            hash_lst = self.hash_book.find(book)
            flag = hash_lst.find(keyword)
            if flag:
                ans.append(book)
        return ans
    
    def print_books(self):
        ans = ""
        for book in self.book_lst:
            hash_lst = self.hash_book.find(book)
            temp = hash_lst.str1()
            # print("checking : " , temp)
            ans += book + ": " + temp
            ans += '\n'
        print(ans)
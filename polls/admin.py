from django.contrib import admin
from .models import Question,Choice
from .models import Author,Book

# #class ChoiceInLine(admin.StackedInline):
# #It takes a lot of screen space to display all the fields for entering related Choice objects.For that reason,
# class ChoiceInLine(admin.TabularInline):
#     model=Choice
#     extra=0
#
# class QuestionAdmin(admin.ModelAdmin):
#     fieldsets=[
#         ("Question 📝",{"fields":["question_text"]}),
#         ("Date Information",{"fields":["pub_date"],"classes":["collapse"]}),
#     ]
#     inlines=[ChoiceInLine]
#     list_display=["question_text","pub_date","was_published_recently"]
#     list_filter=["pub_date"]
#     search_fields=["question_text"]
#
# admin.site.register(Question,QuestionAdmin)
## admin.site.register(Choice)

##new models:

# class BookInline(admin.TabularInline):
#     model = Book
#     extra = 0
#
# class AuthorAdmin(admin.ModelAdmin):
#     fieldsets=[
#         ("Author Information 📝",{"fields":["name","email","publications"]})
#     ]
#     # #inlines = [BookInline]
#     list_display=["name","email","publication_count"]
#     list_filter=["name","email"]
#     search_fields=["name","email"]
#
#     def publication_count(self, obj):
#         return obj.book_set.count()

##admin.site.register(Author)
# admin.site.register(Book)
# admin.site.register(Author,AuthorAdmin)

# #admin.site.site_header = "Polls Administration"
# #admin.site.site_title = "Polls Admin"
# #admin.site.index_title = "Welcome to Polls-App Administration"




























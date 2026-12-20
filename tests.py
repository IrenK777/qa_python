import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    
    
    
    @pytest.mark.parametrize('book', 
                                [
                                'Animal Farm',
                                'А',
                                'Десять негритят', 
                                '@@@!!!$$$',
                                '451'
                                ]      
                                )
    def test_add_new_book_add_book_with_valid_name(self, book):
            collector = BooksCollector()
           
            collector.add_new_book(book)
           
            assert book in collector.get_books_genre()
           
    
    def test_add_new_book_add_book_with_not_unique_name(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Гордость и предубеждение и зомби')

        assert len(collector.get_books_genre()) == 1

    def test_add_new_book_does_not_add_name_longer_than_40(self):
        collector = BooksCollector()
        
        collector.add_new_book('x'*41)

        assert len(collector.get_books_genre()) == 0
    
    
    def test_get_book_genre_book_without_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        
        assert not collector.get_book_genre('Гордость и предубеждение и зомби')

    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_valid_genre_set(self, genre):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', genre)

        assert collector.get_book_genre('Гордость и предубеждение и зомби') == genre

    @pytest.mark.parametrize('book, genre', 
                            [
                                ('Warhammer 40000', 'Фантастика'), 
                                ('Четвертое крыло', 'Фантастика'),
                                ('Убийство на Ниле', 'Детективы')
                            ]
                                )
    def test_get_books_with_specific_genre_get_list_books_by_genre(self, book, genre):
        collector = BooksCollector()
        
        collector.add_new_book(book)
        collector.set_book_genre(book, genre)

        assert collector.get_books_with_specific_genre(genre) == [book]

    @pytest.mark.parametrize('adult_genre_books', 
                            [
                            {'Призрак дома на холме': 'Ужасы'},
                            {'Эркюль Пуаро': 'Детективы'}
                            ]
                            )
    def test_get_books_for_children_returns_empty_for_adult_genres(self, adult_genre_books):
        collector = BooksCollector()
        
        collector.books_genre = adult_genre_books
        
        assert collector.get_books_for_children() == []
    
    def test_add_book_in_favorites_add_one_book_to_favorites(self):
        collector = BooksCollector()
        
        collector.add_new_book('Warhammer 40000')
        collector.add_new_book('Четвертое крыло')
        collector.add_book_in_favorites('Warhammer 40000')

        assert len(collector.get_list_of_favorites_books()) == 1

    
    @pytest.mark.parametrize('book', 
                                    [
                                    'Animal Farm',
                                    'А',
                                    'Десять негритят', 
                                    '@@@!!!$$$',
                                    '451'
                                    ]      
                                    )
    def test_delete_book_from_favorites_favorites_empty_after_delete_valid_names(self, book):
        collector = BooksCollector()
        
        collector.add_new_book(book)
        collector.add_book_in_favorites(book)
        
        collector.delete_book_from_favorites(book)

        assert collector.get_list_of_favorites_books() == []

    def test_delete_book_from_favorites_deletes_one_book(self):
        collector = BooksCollector()
        
        collector.add_new_book('Мара и Морок')
        collector.add_new_book('Братство Кольца')
        
        collector.add_book_in_favorites('Мара и Морок')
        collector.add_book_in_favorites('Братство Кольца')
        
        collector.delete_book_from_favorites('Братство Кольца')

        assert collector.get_list_of_favorites_books() == ['Мара и Морок'] 
         
    @pytest.mark.parametrize('favourite_book', 
                                    [
                                    'Animal Farm',
                                    'А',
                                    'Десять негритят', 
                                    '@@@!!!$$$',
                                    '451'
                                    ]      
                                    )
    def test_get_list_of_favorites_books_returns_book_with_valid_name(self, favourite_book):
        collector = BooksCollector()
        
        collector.add_new_book(favourite_book)
        collector.add_book_in_favorites(favourite_book)

        assert collector.get_list_of_favorites_books() == [favourite_book]

    
    
    
    
    
    
    
    
    
    
    
    


    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
   
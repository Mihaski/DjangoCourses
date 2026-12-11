from django import forms

from catalog.models import Product


class ProductForm(forms.ModelForm):
    forbidden_words = [
        'казино',
        'криптовалюта',
        'крипта',
        'биржа',
        'дешево',
        'бесплатно',
        'обман',
        'полиция',
        'радар',
    ]

    class Meta:
        model = Product
        fields = [
            'product_name',
            'product_describe',
            'product_picture',
            'product_category',
            'product_price',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            if field_name == 'product_category':
                field.widget.attrs['class'] = 'form-select'
            else:
                field.widget.attrs['class'] = 'form-control'

    def clean_product_name(self):
        name = self.cleaned_data['product_name'].casefold()

        for word in self.forbidden_words:
            if word in name:
                raise forms.ValidationError(f'Название содержит запрещённое слово: {word}')

        return self.cleaned_data['product_name']

    def clean_product_describe(self):
        description = self.cleaned_data['product_describe'].casefold()

        for word in self.forbidden_words:
            if word in description:
                raise forms.ValidationError(f'Описание содержит запрещённое слово: {word}')

        return self.cleaned_data['product_describe']

    def clean_price(self):
        price = self.cleaned_data['product_price']

        if price < 0:
            raise forms.ValidationError(f'Цена не может быть отрицательной: {price}')

        return price

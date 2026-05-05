from django import forms


class PlateformeCheckboxWidget(forms.CheckboxSelectMultiple):
    template_name = 'series/widgets/plateforme_checkbox.html'
    
    def __init__(self, attrs=None):
        super().__init__(attrs)
        self.attrs['class'] = 'plateforme-checkbox-group'
from django.shortcuts import render, redirect
from django.views import View
from .forms import IrisForm
from .models import IrisData
from .ml_model import iris_classifier

# Create your views here.

class PredictionView(View):
    template_name = 'classifier/prediction.html'

    def get(self, request):
        form = IrisForm()
        # Get the model accuracy from the trained classifier
        accuracy = iris_classifier.accuracy
        
        context = {
            'form': form,
            'accuracy': round(accuracy * 100, 2),
            'predictions': IrisData.objects.order_by('-created_at')[:5]
        }
        return render(request, self.template_name, context)

    def post(self, request):
        form = IrisForm(request.POST)
        if form.is_valid():
            # Save form without committing
            iris_data = form.save(commit=False)
            
            # Extract features for prediction
            features = [
                form.cleaned_data['sepal_length'],
                form.cleaned_data['sepal_width'],
                form.cleaned_data['petal_length'],
                form.cleaned_data['petal_width']
            ]
            
            # Make prediction
            prediction = iris_classifier.predict(features)
            iris_data.prediction = prediction
            
            # Save the data
            iris_data.save()
            
            return redirect('prediction')
        
        context = {
            'form': form,
            'accuracy': round(iris_classifier.accuracy * 100, 2),
            'predictions': IrisData.objects.order_by('-created_at')[:5]
        }
        return render(request, self.template_name, context)

from .models import CompanyInfo

def company_info(request):
    company = CompanyInfo.objects.first()
    if not company:
        company = CompanyInfo.objects.create()
    return {'company_info': company}
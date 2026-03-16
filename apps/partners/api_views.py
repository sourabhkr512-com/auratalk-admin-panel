
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Partner, PartnerApplication, KYCDocument, PartnerBankDetails
from .serializers import PartnerSerializer, PartnerApplySerializer, KYCDocumentUploadSerializer, BankDetailsSerializer


def _partner_for_request_user(user):
    partner, _ = Partner.objects.get_or_create(
        mobile=user.mobile,
        defaults={'name': user.name or user.mobile, 'user': user},
    )
    if partner.user_id != user.id:
        partner.user = user
        partner.save(update_fields=['user'])
    return partner


@api_view(['GET'])
def partners_list(request):
    qs = Partner.objects.filter(status=Partner.Status.APPROVED).order_by('-id')
    return Response(PartnerSerializer(qs, many=True).data)


@api_view(['POST'])
def partner_apply(request):
    ser = PartnerApplySerializer(data=request.data)
    ser.is_valid(raise_exception=True)

    partner = _partner_for_request_user(request.user)
    data = ser.validated_data

    partner.name = data.get('name', partner.name)
    partner.age = data.get('age', partner.age)
    partner.gender = data.get('gender', partner.gender)
    partner.bio = data.get('bio', partner.bio)
    partner.languages = data.get('languages', partner.languages)
    partner.skills = data.get('skills', partner.skills)
    partner.status = Partner.Status.PENDING
    partner.save()

    app, _ = PartnerApplication.objects.get_or_create(partner=partner)
    app.city = data.get('city', app.city)
    app.state = data.get('state', app.state)
    app.agency_name = data.get('agency_name', app.agency_name)
    app.status = PartnerApplication.ApplicationStatus.DRAFT
    app.save()

    return Response({'success': True, 'partner': PartnerSerializer(partner).data})


@api_view(['POST'])
def upload_document(request):
    partner = _partner_for_request_user(request.user)
    ser = KYCDocumentUploadSerializer(data=request.data)
    ser.is_valid(raise_exception=True)

    doc = KYCDocument.objects.create(
        partner=partner,
        doc_type=ser.validated_data['doc_type'],
        file=ser.validated_data['file'],
    )
    return Response({'success': True, 'document_id': doc.id})


@api_view(['POST'])
def bank_details(request):
    partner = _partner_for_request_user(request.user)
    ser = BankDetailsSerializer(data=request.data)
    ser.is_valid(raise_exception=True)

    obj, _ = PartnerBankDetails.objects.get_or_create(partner=partner)
    for k,v in ser.validated_data.items():
        setattr(obj, k, v)
    obj.save()
    return Response({'success': True})


@api_view(['POST'])
def application_submit(request):
    partner = _partner_for_request_user(request.user)
    app, _ = PartnerApplication.objects.get_or_create(partner=partner)
    app.status = PartnerApplication.ApplicationStatus.SUBMITTED
    app.save(update_fields=['status'])

    return Response({'success': True, 'status': app.status})


@api_view(['GET'])
def application_status(request):
    partner = _partner_for_request_user(request.user)
    app, _ = PartnerApplication.objects.get_or_create(partner=partner)
    return Response({
        'success': True,
        'partner_status': partner.status,
        'application_status': app.status,
    })

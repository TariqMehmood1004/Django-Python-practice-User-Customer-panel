
from api.models import User
from syntaxility_pypi_response_manager import (
    SyntaxilitYPyPiResponseManager,
    SyntaxilitYPagination
)
from rest_framework.views import APIView
from rest_framework.authentication import BasicAuthentication, TokenAuthentication
from rest_framework.permissions import AllowAny, IsAuthenticated


# Function-based View
def index(request):
    try:
        # Get pagination params
        params = SyntaxilitYPagination.get_pagination_params(request.GET)
        page = params["page"]
        limit = params["limit"]
        
        # Get users
        users = User.objects.all()
        
        # Build pagination response
        response = SyntaxilitYPagination.build_pagination_response(
            metadata=[user.to_json() for user in users],
            total=users.count(),
            page=page,
            limit=limit
        )
        
        # Return response
        return SyntaxilitYPyPiResponseManager.HTTP_200_OK(data=response, message="Data fetched successfully")
    except Exception as e:
        return SyntaxilitYPyPiResponseManager.HTTP_500_INTERNAL_SERVER_ERROR(message=str(e))


# Class-based View
class UserAPI(APIView):
    # Set authentication and permission, avoid csrf
    authentication_classes = [TokenAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticated, AllowAny]
    
    # Get all users
    def get(self, request):
        try:
            # Get pagination params
            params = SyntaxilitYPagination.get_pagination_params(request.GET)
            page = params["page"]
            limit = params["limit"]
            
            # Get users
            users = User.objects.all().order_by("-id")
            
            # Build pagination response
            response = SyntaxilitYPagination.build_pagination_response(
                metadata=[user.to_json() for user in users],
                total=users.count(),
                page=page,
                limit=limit
            )
            
            # Return response
            return SyntaxilitYPyPiResponseManager.HTTP_200_OK(data=response, message="Data fetched successfully")
        except Exception as e:
            return SyntaxilitYPyPiResponseManager.HTTP_500_INTERNAL_SERVER_ERROR(message=str(e))
    
    # Create New User
    def post(self, request):
        try:
            name = request.data.get("name")
            phone = request.data.get("phone")
            email = request.data.get("email")
            username = request.data.get("username")
            
            already_existed = User.objects.filter(email=email).first()
            if already_existed:
                return SyntaxilitYPyPiResponseManager.HTTP_409_CONFLICT(message="User already exists.")
            
            if email is None or username is None:
                return SyntaxilitYPyPiResponseManager.HTTP_400_BAD_REQUEST(message="Email and username are required.")
            
            user = User.objects.create(
                name=name,
                username=username,
                email=email,
                phone=phone
            )
            
            response = SyntaxilitYPagination.build_pagination_response(
                metadata=user.to_json(),
                total=1,
                page=1,
                limit=1
            )
            
            return SyntaxilitYPyPiResponseManager.HTTP_201_CREATED(data=response, message="User created successfully.")
        except Exception as e:
            return SyntaxilitYPyPiResponseManager.HTTP_500_INTERNAL_SERVER_ERROR(message=str(e))
    
    # Delete the user
    def delete(self, request):
        try:
            pk_id = request.GET.get("id")
            if pk_id is None:
                return SyntaxilitYPyPiResponseManager.HTTP_400_BAD_REQUEST(message="Id is required.")
            
            user = User.objects.filter(id=pk_id).first()
            if user is None:
                return SyntaxilitYPyPiResponseManager.HTTP_404_NOT_FOUND(message="User not found.")
            
            user.delete()
            
            return SyntaxilitYPyPiResponseManager.HTTP_200_OK(data=True, message="User deleted successfully.")
        except Exception as e:
            return SyntaxilitYPyPiResponseManager.HTTP_500_INTERNAL_SERVER_ERROR(message=str(e))
    
    # Update the user
    def put(self, request):
        try:
            pk_id = request.GET.get("id")
            if pk_id is None:
                return SyntaxilitYPyPiResponseManager.HTTP_400_BAD_REQUEST(message="Id is required.")
            
            user = User.objects.filter(id=pk_id).first()
            if user is None:
                return SyntaxilitYPyPiResponseManager.HTTP_404_NOT_FOUND(message="User not found.")
            
            name = request.data.get("name")
            phone = request.data.get("phone")
            email = request.data.get("email")
            username = request.data.get("username")
            
            user.name = name
            user.phone = phone
            user.email = email
            user.username = username
            user.save()
            
            response = SyntaxilitYPagination.build_pagination_response(
                metadata=user.to_json(),
                total=1,
                page=1,
                limit=1
            )
            
            return SyntaxilitYPyPiResponseManager.HTTP_200_OK(data=response, message="User updated successfully.")
        except Exception as e:
            return SyntaxilitYPyPiResponseManager.HTTP_500_INTERNAL_SERVER_ERROR(
                message=str(e)
            )
      

# Tokens
from rest_framework.authtoken.models import Token
def GET_TOKEN(request):
    try:
        id = request.GET.get("id")
        user = User.objects.get(id=id)
        
        token, created = Token.objects.get_or_create(user=user)
        print(f"Token: {token}")
        
        response = SyntaxilitYPagination.build_pagination_response(
            metadata={
                "access": token.key,
                "user": user.to_json(),
            },
            total=1,
            page=1,
            limit=1
        )
        return SyntaxilitYPyPiResponseManager.HTTP_200_OK(data=response, message="Token fetched successfully.")
    except Exception as e:
        return SyntaxilitYPyPiResponseManager.HTTP_500_INTERNAL_SERVER_ERROR(message=str(e))
            
            
            
            
            
            
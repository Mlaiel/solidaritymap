"""
Role-Based Access Control (RBAC) utilities.
"""
from fastapi import Depends, HTTPException, status
from functools import wraps
from typing import List, Callable
from microservices.shared.models.user import User
from shared_services.authentication.oauth2 import get_current_user


def require_role(*allowed_roles: str):
    """
    Decorator to require specific roles for an endpoint.
    
    Usage:
        @app.get("/admin")
        @require_role("admin", "superadmin")
        async def admin_endpoint(user: User = Depends(get_current_user)):
            ...
    
    Args:
        allowed_roles: List of role names that are allowed
    """
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(*args, user: User = Depends(get_current_user), **kwargs):
            # Check if user has any of the allowed roles
            user_roles = get_user_roles(user)
            
            if not any(role in allowed_roles for role in user_roles):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"Requires one of roles: {', '.join(allowed_roles)}"
                )
            
            return await func(*args, user=user, **kwargs)
        return wrapper
    return decorator


def require_module_access(*allowed_modules: str):
    """
    Decorator to require access to specific modules.
    
    Usage:
        @app.get("/ia2good/cases")
        @require_module_access("ia2good")
        async def get_cases(user: User = Depends(get_current_user)):
            ...
    
    Args:
        allowed_modules: List of module names that are allowed
    """
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(*args, user: User = Depends(get_current_user), **kwargs):
            # Check if user has access to any of the modules
            user_modules = get_user_modules(user)
            
            if not any(module in allowed_modules for module in user_modules):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"Requires access to one of modules: {', '.join(allowed_modules)}"
                )
            
            return await func(*args, user=user, **kwargs)
        return wrapper
    return decorator


def require_permission(*required_permissions: str):
    """
    Decorator to require specific permissions.
    
    Usage:
        @app.post("/cases")
        @require_permission("cases:write", "cases:create")
        async def create_case(user: User = Depends(get_current_user)):
            ...
    
    Args:
        required_permissions: List of permission strings required
    """
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(*args, user: User = Depends(get_current_user), **kwargs):
            # Check if user has all required permissions
            user_permissions = get_user_permissions(user)
            
            if not all(perm in user_permissions for perm in required_permissions):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"Requires permissions: {', '.join(required_permissions)}"
                )
            
            return await func(*args, user=user, **kwargs)
        return wrapper
    return decorator


def get_user_roles(user: User) -> List[str]:
    """
    Get list of roles for a user.
    
    Args:
        user: User object
        
    Returns:
        List of role names
    """
    # TODO: Query user_roles table when implemented
    # For now, return basic role based on user status
    if user.status == "active":
        return ["user"]
    return []


def get_user_modules(user: User) -> List[str]:
    """
    Get list of modules a user has access to.
    
    Args:
        user: User object
        
    Returns:
        List of module names
    """
    # TODO: Query user_roles table when implemented
    # For now, return all modules for active users
    if user.status == "active":
        return ["ia2good", "guardian", "eduverify", "medcare"]
    return []


def get_user_permissions(user: User) -> List[str]:
    """
    Get list of permissions for a user.
    
    Args:
        user: User object
        
    Returns:
        List of permission strings
    """
    # TODO: Query user_roles and permissions tables when implemented
    # For now, return basic permissions for active users
    if user.status == "active":
        return ["read", "write"]
    return []


def has_role(user: User, role: str) -> bool:
    """
    Check if user has a specific role.
    
    Args:
        user: User object
        role: Role name to check
        
    Returns:
        True if user has role, False otherwise
    """
    return role in get_user_roles(user)


def has_module_access(user: User, module: str) -> bool:
    """
    Check if user has access to a specific module.
    
    Args:
        user: User object
        module: Module name to check
        
    Returns:
        True if user has access, False otherwise
    """
    return module in get_user_modules(user)


def has_permission(user: User, permission: str) -> bool:
    """
    Check if user has a specific permission.
    
    Args:
        user: User object
        permission: Permission string to check
        
    Returns:
        True if user has permission, False otherwise
    """
    return permission in get_user_permissions(user)

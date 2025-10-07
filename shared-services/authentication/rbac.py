"""Role-Based Access Control (RBAC) implementation"""

from typing import List, Optional
from functools import wraps
from fastapi import HTTPException, status, Depends
from .oauth2 import get_current_user


# Define roles hierarchy
ROLES_HIERARCHY = {
    "super_admin": 100,
    "admin": 80,
    "moderator": 60,
    "volunteer": 40,
    "user": 20,
    "guest": 10,
}

# Module-specific roles
MODULE_ROLES = {
    "ia2good": ["volunteer", "coordinator", "admin"],
    "guardian": ["user", "guardian", "admin"],
    "eduverify": ["student", "teacher", "admin"],
    "medcare": ["patient", "doctor", "nurse", "admin"],
}


def has_permission(user_roles: List[str], required_role: str) -> bool:
    """
    Check if user has required permission level
    
    Args:
        user_roles: List of user's roles
        required_role: Minimum required role
        
    Returns:
        True if user has permission, False otherwise
    """
    required_level = ROLES_HIERARCHY.get(required_role, 0)
    
    for role in user_roles:
        user_level = ROLES_HIERARCHY.get(role, 0)
        if user_level >= required_level:
            return True
    
    return False


def require_role(role: str):
    """
    Decorator to require a specific role for an endpoint
    
    Args:
        role: Required role name
        
    Returns:
        Decorator function
    """
    async def role_checker(current_user: dict = Depends(get_current_user)):
        user_roles = current_user.get("roles", [])
        
        if not has_permission(user_roles, role):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Insufficient permissions. Required role: {role}"
            )
        
        return current_user
    
    return role_checker


def require_module_access(module: str):
    """
    Decorator to require access to a specific module
    
    Args:
        module: Module name (ia2good, guardian, eduverify, medcare)
        
    Returns:
        Decorator function
    """
    async def module_checker(current_user: dict = Depends(get_current_user)):
        user_modules = current_user.get("modules", [])
        
        if module not in user_modules:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied to module: {module}"
            )
        
        return current_user
    
    return module_checker


def require_permission(permission: str):
    """
    Decorator to require a specific permission
    
    Args:
        permission: Permission string (e.g., "cases:write", "users:delete")
        
    Returns:
        Decorator function
    """
    async def permission_checker(current_user: dict = Depends(get_current_user)):
        user_permissions = current_user.get("permissions", [])
        
        if permission not in user_permissions:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Missing required permission: {permission}"
            )
        
        return current_user
    
    return permission_checker


def check_module_role(user: dict, module: str, required_role: str) -> bool:
    """
    Check if user has required role for a specific module
    
    Args:
        user: User dictionary with roles information
        module: Module name
        required_role: Required role for the module
        
    Returns:
        True if user has the role, False otherwise
    """
    module_roles = user.get("module_roles", {})
    user_module_roles = module_roles.get(module, [])
    
    return required_role in user_module_roles

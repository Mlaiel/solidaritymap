"""
Unit tests for RBAC (Role-Based Access Control)
Tests permissions, roles, and access control logic
"""
import pytest
import sys
import os

# Add shared-services to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../shared-services'))

from authentication.rbac import (
    Permission, Role, ROLE_PERMISSIONS, RBACManager
)


class TestRBAC:
    """Test suite for RBAC functionality"""
    
    def test_permission_enum(self):
        """Test Permission enum values"""
        assert Permission.READ == "read"
        assert Permission.WRITE == "write"
        assert Permission.DELETE == "delete"
        assert Permission.ADMIN == "admin"
        assert Permission.CASE_CREATE == "ia2good:case:create"
        assert Permission.VOLUNTEER_MANAGE == "ia2good:volunteer:manage"
    
    def test_role_enum(self):
        """Test Role enum values"""
        assert Role.SUPER_ADMIN == "super_admin"
        assert Role.ADMIN == "admin"
        assert Role.USER == "user"
        assert Role.IA2GOOD_VOLUNTEER == "ia2good_volunteer"
        assert Role.GUARDIAN_USER == "guardian_user"
    
    def test_role_permissions_mapping(self):
        """Test that role permissions mapping is defined"""
        assert ROLE_PERMISSIONS is not None
        assert Role.SUPER_ADMIN in ROLE_PERMISSIONS
        assert Role.ADMIN in ROLE_PERMISSIONS
        assert Role.USER in ROLE_PERMISSIONS
    
    def test_super_admin_has_all_permissions(self):
        """Test that super admin has all permissions"""
        super_admin_perms = ROLE_PERMISSIONS[Role.SUPER_ADMIN]
        all_perms = list(Permission)
        
        assert len(super_admin_perms) == len(all_perms)
        for perm in all_perms:
            assert perm in super_admin_perms


class TestRBACManager:
    """Test suite for RBACManager class"""
    
    def test_init(self):
        """Test RBACManager initialization"""
        manager = RBACManager()
        assert manager is not None
    
    def test_has_permission_single_role(self):
        """Test permission check with single role"""
        manager = RBACManager()
        
        # Super admin should have all permissions
        assert manager.has_permission([Role.SUPER_ADMIN], Permission.READ) is True
        assert manager.has_permission([Role.SUPER_ADMIN], Permission.WRITE) is True
        assert manager.has_permission([Role.SUPER_ADMIN], Permission.ADMIN) is True
    
    def test_has_permission_multiple_roles(self):
        """Test permission check with multiple roles"""
        manager = RBACManager()
        
        # User with multiple roles
        roles = [Role.USER, Role.IA2GOOD_VOLUNTEER]
        
        # Should have at least read permission (from USER role)
        assert manager.has_permission(roles, Permission.READ) is True
    
    def test_has_permission_no_permission(self):
        """Test permission check when user doesn't have permission"""
        manager = RBACManager()
        
        # Basic user shouldn't have admin permission
        assert manager.has_permission([Role.USER], Permission.ADMIN) is False
    
    def test_has_permission_empty_roles(self):
        """Test permission check with empty roles list"""
        manager = RBACManager()
        
        # No roles means no permissions
        assert manager.has_permission([], Permission.READ) is False
    
    def test_has_any_permission(self):
        """Test has_any_permission method"""
        manager = RBACManager()
        
        # Super admin should have any of these permissions
        permissions = [Permission.READ, Permission.WRITE, Permission.DELETE]
        assert manager.has_any_permission([Role.SUPER_ADMIN], permissions) is True
        
        # User should have at least READ
        assert manager.has_any_permission([Role.USER], permissions) is True
    
    def test_has_all_permissions(self):
        """Test has_all_permissions method"""
        manager = RBACManager()
        
        # Super admin should have all permissions
        permissions = [Permission.READ, Permission.WRITE, Permission.DELETE]
        assert manager.has_all_permissions([Role.SUPER_ADMIN], permissions) is True
        
        # Basic user shouldn't have all these permissions
        assert manager.has_all_permissions([Role.USER], permissions) is False
    
    def test_get_user_permissions(self):
        """Test getting all permissions for user roles"""
        manager = RBACManager()
        
        # Get permissions for super admin
        perms = manager.get_user_permissions([Role.SUPER_ADMIN])
        assert len(perms) > 0
        assert Permission.READ in perms
        assert Permission.WRITE in perms
    
    def test_get_user_permissions_multiple_roles(self):
        """Test getting permissions with multiple roles (union)"""
        manager = RBACManager()
        
        # Get permissions for user with multiple roles
        roles = [Role.USER, Role.IA2GOOD_VOLUNTEER]
        perms = manager.get_user_permissions(roles)
        
        assert len(perms) > 0
        assert Permission.READ in perms
    
    def test_module_specific_permissions(self):
        """Test module-specific permission checks"""
        manager = RBACManager()
        
        # IA2GOOD coordinator should have IA2GOOD permissions
        roles = [Role.IA2GOOD_COORDINATOR]
        assert manager.has_permission(roles, Permission.CASE_CREATE) is True
        
        # But shouldn't have Guardian permissions
        assert manager.has_permission(roles, Permission.ALERT_MANAGE) is False
    
    def test_check_module_access(self):
        """Test module access checking"""
        manager = RBACManager()
        
        # IA2GOOD roles should have access to IA2GOOD module
        assert manager.check_module_access([Role.IA2GOOD_VOLUNTEER], "ia2good") is True
        
        # But not to other modules
        assert manager.check_module_access([Role.IA2GOOD_VOLUNTEER], "guardian") is False
        
        # Super admin should have access to all modules
        assert manager.check_module_access([Role.SUPER_ADMIN], "ia2good") is True
        assert manager.check_module_access([Role.SUPER_ADMIN], "guardian") is True
    
    def test_get_role_hierarchy(self):
        """Test role hierarchy"""
        manager = RBACManager()
        
        # Super admin should be highest level
        hierarchy = manager.get_role_hierarchy()
        assert hierarchy[Role.SUPER_ADMIN] > hierarchy[Role.ADMIN]
        assert hierarchy[Role.ADMIN] > hierarchy[Role.USER]
    
    def test_is_higher_role(self):
        """Test comparing role levels"""
        manager = RBACManager()
        
        # Super admin is higher than admin
        assert manager.is_higher_role(Role.SUPER_ADMIN, Role.ADMIN) is True
        
        # Admin is higher than user
        assert manager.is_higher_role(Role.ADMIN, Role.USER) is True
        
        # User is not higher than admin
        assert manager.is_higher_role(Role.USER, Role.ADMIN) is False
    
    def test_can_assign_role(self):
        """Test if user can assign a role to another user"""
        manager = RBACManager()
        
        # Super admin can assign any role
        assert manager.can_assign_role([Role.SUPER_ADMIN], Role.ADMIN) is True
        assert manager.can_assign_role([Role.SUPER_ADMIN], Role.USER) is True
        
        # Admin can assign user roles but not super admin
        assert manager.can_assign_role([Role.ADMIN], Role.USER) is True
        assert manager.can_assign_role([Role.ADMIN], Role.SUPER_ADMIN) is False
        
        # User can't assign any roles
        assert manager.can_assign_role([Role.USER], Role.USER) is False
    
    def test_validate_role_combination(self):
        """Test validation of role combinations"""
        manager = RBACManager()
        
        # Valid combinations
        valid_roles = [Role.USER, Role.IA2GOOD_VOLUNTEER]
        assert manager.validate_role_combination(valid_roles) is True
        
        # Invalid: Can't be both patient and doctor
        invalid_roles = [Role.MEDCARE_PATIENT, Role.MEDCARE_DOCTOR]
        assert manager.validate_role_combination(invalid_roles) is False

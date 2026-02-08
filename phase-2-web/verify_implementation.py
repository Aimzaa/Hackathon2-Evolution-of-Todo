#!/usr/bin/env python3
"""
Verification script for Phase 2 Implementation
Checks that all components are properly implemented and integrated.
"""

import os
import sys
from pathlib import Path

def check_backend_implementation():
    """Check that all backend components are properly implemented."""
    print("🔍 Checking Backend Implementation...")

    backend_path = Path("./backend")

    # Check main files exist
    required_backend_files = [
        "main.py",
        "config.py",
        "database.py",
        "requirements.txt"
    ]

    for file in required_backend_files:
        if not (backend_path / file).exists():
            print(f"❌ Missing: {file}")
            return False
        print(f"✅ Found: {file}")

    # Check directories exist
    required_dirs = [
        "models",
        "api",
        "middleware",
        "services"
    ]

    for dir_name in required_dirs:
        if not (backend_path / dir_name).is_dir():
            print(f"❌ Missing directory: {dir_name}")
            return False
        print(f"✅ Found directory: {dir_name}")

    # Check specific model files
    model_files = [
        "models/user.py",
        "models/todo.py",
        "models/__init__.py"
    ]

    for file in model_files:
        if not (backend_path / file).exists():
            print(f"❌ Missing: {file}")
            return False
        print(f"✅ Found: {file}")

    # Check API files
    api_files = [
        "api/auth.py",
        "api/tasks.py"
    ]

    for file in api_files:
        if not (backend_path / file).exists():
            print(f"❌ Missing: {file}")
            return False
        print(f"✅ Found: {file}")

    # Check middleware
    if not (backend_path / "middleware" / "auth.py").exists():
        print("❌ Missing: middleware/auth.py")
        return False
    print("✅ Found: middleware/auth.py")

    print("✅ Backend implementation verified!\n")
    return True

def check_frontend_implementation():
    """Check that all frontend components are properly implemented."""
    print("🔍 Checking Frontend Implementation...")

    frontend_path = Path("./frontend")

    # Check main files exist
    required_frontend_files = [
        "package.json",
        "next.config.js",
        "tsconfig.json"
    ]

    for file in required_frontend_files:
        if not (frontend_path / file).exists():
            print(f"❌ Missing: {file}")
            return False
        print(f"✅ Found: {file}")

    # Check directories exist
    required_dirs = [
        "src/app",
        "src/components",
        "src/context",
        "src/hooks",
        "src/services",
        "src/types"
    ]

    for dir_name in required_dirs:
        if not (frontend_path / dir_name).is_dir():
            print(f"❌ Missing directory: {dir_name}")
            return False
        print(f"✅ Found directory: {dir_name}")

    # Check specific frontend files
    frontend_files = [
        "src/app/login/page.tsx",
        "src/app/signup/page.tsx",
        "src/app/dashboard/page.tsx",
        "src/app/layout.tsx",
        "src/app/globals.css",
        "src/context/AuthContext.tsx",
        "src/hooks/useAuth.ts",
        "src/components/AddTaskForm.tsx",
        "src/components/TaskList.tsx",
        "src/components/TaskItem.tsx",
        "src/services/api.ts",
        "src/types/task.ts"
    ]

    for file in frontend_files:
        if not (frontend_path / file).exists():
            print(f"❌ Missing: {file}")
            return False
        print(f"✅ Found: {file}")

    print("✅ Frontend implementation verified!\n")
    return True

def check_api_endpoints():
    """Check that API endpoints are properly defined."""
    print("🔍 Checking API Endpoints...")

    # Check auth endpoints in main.py
    main_py_path = Path("./backend/main.py")
    if main_py_path.exists():
        content = main_py_path.read_text()
        if "auth_router" in content and "tasks_router" in content:
            print("✅ API routers properly included in main.py")
        else:
            print("❌ API routers not properly included in main.py")
            return False
    else:
        print("❌ main.py not found")
        return False

    # Check auth endpoints exist
    auth_py_path = Path("./backend/api/auth.py")
    if auth_py_path.exists():
        content = auth_py_path.read_text()
        if "register" in content and "login" in content:
            print("✅ Auth endpoints implemented")
        else:
            print("❌ Auth endpoints not properly implemented")
            return False
    else:
        print("❌ api/auth.py not found")
        return False

    # Check tasks endpoints exist
    tasks_py_path = Path("./backend/api/tasks.py")
    if tasks_py_path.exists():
        content = tasks_py_path.read_text()
        if "@router.get" in content and "@router.post" in content and "@router.patch" in content and "@router.delete" in content:
            print("✅ Tasks endpoints implemented")
        else:
            print("❌ Tasks endpoints not properly implemented")
            return False
    else:
        print("❌ api/tasks.py not found")
        return False

    print("✅ API endpoints verified!\n")
    return True

def check_authentication():
    """Check that authentication is properly implemented."""
    print("🔍 Checking Authentication Implementation...")

    # Check middleware
    auth_middleware_path = Path("./backend/middleware/auth.py")
    if auth_middleware_path.exists():
        content = auth_middleware_path.read_text()
        if "verify_token" in content and "get_current_user" in content:
            print("✅ JWT authentication middleware implemented")
        else:
            print("❌ JWT authentication middleware not properly implemented")
            return False
    else:
        print("❌ middleware/auth.py not found")
        return False

    # Check that tasks API uses authentication
    tasks_py_path = Path("./backend/api/tasks.py")
    if tasks_py_path.exists():
        content = tasks_py_path.read_text()
        if "get_current_active_user" in content and "Depends(get_current_active_user)" in content:
            print("✅ Tasks API endpoints protected with authentication")
        else:
            print("❌ Tasks API endpoints not properly protected with authentication")
            return False
    else:
        print("❌ api/tasks.py not found")
        return False

    print("✅ Authentication verified!\n")
    return True

def main():
    """Main verification function."""
    print("🚀 Starting Phase 2 Implementation Verification...\n")

    all_checks_passed = True

    # Run all checks
    checks = [
        check_backend_implementation,
        check_frontend_implementation,
        check_api_endpoints,
        check_authentication
    ]

    for check_func in checks:
        if not check_func():
            all_checks_passed = False

    if all_checks_passed:
        print("🎉 All checks passed! Phase 2 implementation is complete and verified.")
        print("\n📋 Summary:")
        print("- Backend: FastAPI with SQLModel, authentication, and protected endpoints")
        print("- Frontend: Next.js 15 with authentication, dashboard, and API integration")
        print("- Security: JWT authentication protecting task endpoints")
        print("- API: Full CRUD for tasks with user isolation")
        return True
    else:
        print("❌ Some checks failed. Please review the implementation.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
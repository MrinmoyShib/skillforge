from .analytics import AdminAnalyticsOutputSerializer
from .problems import (
    AdminProblemCreateUpdateSerializer,
    AdminProblemDetailSerializer,
    AdminProblemListSerializer,
    AdminTestCaseSerializer,
    AdminVerifySolutionInputSerializer,
    AdminVerifySolutionOutputSerializer,
)
from .projects import (
    AdminProjectCreateUpdateSerializer,
    AdminProjectDetailSerializer,
    AdminProjectListSerializer,
    AdminProjectMilestoneSerializer,
)
from .submissions import (
    AdminSubmissionDetailSerializer,
    AdminSubmissionListSerializer,
)
from .users import (
    AdminAdjustXPInputSerializer,
    AdminUserDetailSerializer,
    AdminUserListSerializer,
    AdminUserUpdateSerializer,
)


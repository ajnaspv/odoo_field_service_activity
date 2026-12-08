from odoo import fields, models,api
from datetime import datetime

class ProjectTask(models.Model):
    _inherit = "project.task"

    @api.model_create_multi
    def create(self, values):
        """Overridden the create method
        checks task create under special category or not
        Schedule Field Service activity for special category under tasks."""
        res = super(ProjectTask, self).create(values)
        if (self.env.ref('field_service_activity.project_special_home_construction').id == res.project_id.id):
            res.activity_schedule(
                    act_type_xmlid="field_service_activity.activity_type_field_service",
                    summary= "Field Service Activity",
                    date_deadline=datetime.today(),
                    user_id=self.user_ids.id,
            )
        return res


from django.contrib.auth.models import Group,Permission
def create_groups_permissions(sender,**kwargs):
    try:
        readers_group,created = Group.objects.get_or_create(name='Readers')
        authors_group,created = Group.objects.get_or_create(name='Authors')
        editors_group,created = Group.objects.get_or_create(name='Editors')

        readers_permissioins = [
            Permission.objects.get(codename="view_post"),
        ]
        
        authors_permissioins = [
            Permission.objects.get(codename="view_post"),
            Permission.objects.get(codename="add_post"),
            Permission.objects.get(codename="change_post"),
            Permission.objects.get(codename="delete_post"),
        ]
        can_publish,created = Permission.objects.get_or_create(codename="can_publish",content_type_id = 8,name='Can Publish Post')
        editors_permissioins = [
            can_publish,
            Permission.objects.get(codename="view_post"),
            Permission.objects.get(codename="add_post"),
            Permission.objects.get(codename="change_post"),
            Permission.objects.get(codename="delete_post"),
        ]

        readers_group.permissions.set(readers_permissioins)
        authors_group.permissions.set(authors_permissioins)
        editors_group.permissions.set(editors_permissioins)
        print('Groups and Premissions Created Succesfully')
    except Exception as e:
        print(f"An Error occured {e}")






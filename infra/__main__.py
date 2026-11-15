"""A Python Pulumi program"""

import pulumi
import pulumi_command as command


# Connecting to resource
conn = command.remote.ConnectionArgs(
    host="172.23.144.189",
    user="POC",
    password=pulumi.Config().require_secret("wslPassword"),
)
# Testing connection to wsl
test = command.remote.Command("test",
    connection=conn,
    create="echo hello from wsl",
)

# Cloning repo from github to get started
#clone_repo = command.remote.Command("clone-repo",
#    connection=conn,
 #   create="rm -rf ~/Chand && git clone https://github.com/cmd-3324/Chand.git ~/Chand",
#    opts=pulumi.ResourceOptions(depends_on=[test]),
#)


# Creating venv for project

create_venv = command.remote.Command("create venv", 
    connection = conn,
    create="""cd ~/Chand && python3 -m venv venv"""
    #opts = pulumi.ResourceOptions(depends_on=[clone_repo]),
)





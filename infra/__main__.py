import pulumi as plm
import pulumi_command as command
from ptemp import WSLProject

config = plm.Config()

wsl_password = config.require_secret("wslPassword")

# I set the values in Conn to Pulumi.<stackname>.yaml file. In this case , it is ...dev.yaml. 
# pulumi config set --secert or No secert <valuename> <value> --stack <stack name> (default is selected stack)

conn = command.remote.ConnectionArgs(
    host=config.get("wslHost"),
    user=config.get("wslUser") or "POC",
    password=wsl_password,
)

url = "https://github.com/cmd-3324/Chand.git"

chand = WSLProject("Chand", conn,url, "~/ChandTest")

chand.setup_db = command.remote.Command(
    "setup-db",
    connection=conn,
    create=plm.Output.concat(
        "printf '%s\\n' '",
        wsl_password,
        "' | sudo -S env DEBIAN_FRONTEND=noninteractive apt-get update && ",
        "printf '%s\\n' '",
        wsl_password,
        "' | sudo -S env DEBIAN_FRONTEND=noninteractive apt-get install -y postgresql postgresql-contrib && ",
        "printf '%s\\n' '",
        wsl_password,
        "' | sudo -S service postgresql start",
    ),
    delete = plm.Output.concat(
    "printf '%s\\n' '",
    wsl_password,
    "' | sudo -S env DEBIAN_FRONTEND=noninteractive apt-get remove -y postgresql postgresql-contrib",
    )
    
    ),
    opts = plm.ResourceOptions(depends_on=[chand.sync])
    
)
# we have to think of this.
# I USE A CLASS I WROTE IT MYSELF. IT'S ON MY GITHUB GISTS. YOU CAN DOWNLOAD IT. CREATE A PTH FILE IN VENV/LIB/SITE-PACKAGES  and past path of download code snippet on your device there. EAsy!

#pulumi.export("wsl_host", host)
#pulumi.export("dir_check_output", check_dir.stdout)
#pulumi.export("db_setup_output", setup_db.stdout)



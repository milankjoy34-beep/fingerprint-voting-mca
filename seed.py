from argon2 import PasswordHasher
from app import create_app
from app.extensions import db
from app.models import Admin,Voter,Election,Candidate

app=create_app()
ph=PasswordHasher()
with app.app_context():
    db.create_all()
    if not Admin.query.filter_by(username="admin").first():
        db.session.add(Admin(username="admin",password_hash=ph.hash("admin123")))
    e=Election.query.filter_by(title="College Student Council 2026").first()
    if not e:
        e=Election(title="College Student Council 2026",description="Demo election for MCA presentation",status="active")
        db.session.add(e); db.session.flush()
    for name,code,fp in [("Akhil Demo","VOTER001",1001),("Anu Demo","VOTER002",1002),("Rahul Demo","VOTER003",1003),("Meera Demo","VOTER004",1004)]:
        if not Voter.query.filter_by(voter_code=code).first():
            db.session.add(Voter(name=name,voter_code=code,fingerprint_id=fp))
    if Candidate.query.filter_by(election_id=e.id).count()==0:
        db.session.add_all([Candidate(election_id=e.id,name="Candidate A",symbol="★"),
                            Candidate(election_id=e.id,name="Candidate B",symbol="◆"),
                            Candidate(election_id=e.id,name="Candidate C",symbol="●")])
    db.session.commit()
    print("Seed complete: admin/admin123; fingerprint IDs 1001-1004.")

/*
  Stub: replace the names and the doc text. Rules: SysMLEdge playbooks/good-model.md 2.6.0, section 7.
*/
package PackageNameRequirements {
  private import ScalarValues::*;
  private import VerificationCases::*;

  part def System;

  requirement def ReqExample {
    attribute requirementId : String = "R1";
    subject system : System;
    doc /* The system shall … (one claim). */
    doc /* Why: … (reason, kept out of the shall text). */
    // add when the requirement has a condition:  assume constraint { <condition> }
    // add for an obligation:  require constraint { <expression> }
  }
  requirement reqExample : ReqExample;

  verification def VerifyReqExample {
    subject system : System;
    objective {
      verify reqExample;
    }
    metadata VerificationMethod { kind = VerificationMethodKind::test; }
  }
}

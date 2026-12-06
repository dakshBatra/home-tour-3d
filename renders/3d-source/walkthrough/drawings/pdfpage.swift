import Foundation
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers
let a=CommandLine.arguments; let doc=CGPDFDocument(URL(fileURLWithPath:a[1]) as CFURL)!; let n=Int(a[2])!; let W=Double(a[4])!
let pg=doc.page(at:n)!; let r=pg.getBoxRect(.mediaBox); let s=W/Double(r.width); let w=Int(W), h=Int(Double(r.height)*s)
let ctx=CGContext(data:nil,width:w,height:h,bitsPerComponent:8,bytesPerRow:0,space:CGColorSpaceCreateDeviceRGB(),bitmapInfo:CGImageAlphaInfo.noneSkipLast.rawValue)!
ctx.setFillColor(CGColor(red:1,green:1,blue:1,alpha:1)); ctx.fill(CGRect(x:0,y:0,width:w,height:h)); ctx.scaleBy(x:s,y:s); ctx.drawPDFPage(pg)
let img=ctx.makeImage()!; let d=CGImageDestinationCreateWithURL(URL(fileURLWithPath:a[3]) as CFURL,UTType.png.identifier as CFString,1,nil)!; CGImageDestinationAddImage(d,img,nil); CGImageDestinationFinalize(d)

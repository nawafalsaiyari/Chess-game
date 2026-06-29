package chessGameProject;

public class King extends Piece{
	public King(Color c) {
		super(c);
		value = 100;
		first = true;
	}
	public boolean legalMove(Piece[][] board, Position from, Position to) {
		int rowDiff = Math.abs(from.getRow()-to.getRow());//math.abs Major bug fix
		int colDiff = Math.abs(from.getColumn()-to.getColumn());
		return canLandOn(board, from, to) 
				&&rowDiff<2 //can move 1 or 0 rows
				&& colDiff <2;// can move 1 or 0 columns
	}
	public String toString() {
		return(this.color== Color.WHITE)?"K":"k";
	}
}
